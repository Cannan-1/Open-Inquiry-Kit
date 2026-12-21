// Print a local manuscript. Node modules are supplied by the publishing environment.
const fs = require("node:fs");
const path = require("node:path");
const {pathToFileURL} = require("node:url");
const {chromium} = require("playwright");
const [specPath, target] = process.argv.slice(2);
const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
const esc = s => s.replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;").replaceAll('"',"&quot;");
let tex, cssPath;
function math(src, display) {
  if (!tex) {
    tex = require(process.env.OIK_KATEX_MODULE || "katex");
    cssPath = process.env.OIK_KATEX_DIR ?
      path.join(process.env.OIK_KATEX_DIR,"katex.min.css") :
      path.join(path.dirname(require.resolve("katex")),"katex.min.css");
    if (!fs.existsSync(cssPath)) throw Error("Supply a KaTeX dist directory with fonts");
  }
  return tex.renderToString(src,{displayMode:display,output:"html",strict:"error",throwOnError:true,trust:false});
}
function inline(s) {
  const chunks = s.split(/(\$[^$\n]+\$|\*\*[^*\n]+\*\*|`[^`\n]+`)/g);
  return chunks.map((t,i)=>{
    if(i%2===0) return esc(t);
    if(t.startsWith("$")) return '<span class="inline">'+math(t.slice(1,-1),false)+'</span>';
    if(t.startsWith("**"))return "<b>"+inline(t.slice(2,-2))+"</b>";
    return "<code>"+esc(t.slice(1,-1))+"</code>";
  }).join("");
}
function block(s) {
  s=s.trim();
  if(s.startsWith("```"))return "<pre>"+esc(s.split("\n").slice(1,-1).join("\n"))+"</pre>";
  if(s.startsWith("$$") && s.endsWith("$$")) {
    let expr=s.slice(2,-2).trim(), num="";
    expr=expr.replace(/\\tag\{([^{}]+)\}\s*$/,(_,n)=>{num="("+esc(n)+")"; return "";});
    return '<div class="equation"><div class="expression">'+math(expr,true)+'</div><span class="num">'+num+"</span></div>";
  }
  const h=s.match(/^(#{1,3}) (.+)$/s);
  if(h)return "<h"+h[1].length+">"+inline(h[2])+"</h"+h[1].length+">";
  if(s.startsWith("> ")) return "<aside>"+inline(s.slice(2))+"</aside>";
  if(s.startsWith("*") && s.endsWith("*") && !s.startsWith("**"))return "<address>"+inline(s.slice(1,-1))+"</address>";
  if(s.startsWith("![")){
    const f=s.match(/^!\[(.*)\]\(([^)]+)\)$/s);
    if(!f || !Object.hasOwn(spec.images,f[2]))throw Error("Use an image from the document directory");
    return '<figure><img src="'+spec.images[f[2]]+'"><figcaption>'+inline(f[1])+"</figcaption></figure>";
  }
  if(s.startsWith("|")){
    const rows=s.split("\n").filter((_,i)=>i!==1);
    return "<table>"+rows.map((r,i)=>{
      let tag=i===0?"th":"td";
      return "<tr>"+r.slice(1,-1).split("|").map(t=>"<"+tag+">"+inline(t.trim())+"</"+tag+">").join("")+"</tr>";
    }).join("")+"</table>";
  }
  if(/^- /.test(s))return "<ul>"+s.split("\n").map(x=>"<li>"+inline(x.replace(/^- /,""))+"</li>").join("")+"</ul>";
  return "<p>"+inline(s.replace(/\n/g," "))+"</p>";
}
async function main(){
  const content=spec.pages.map(p=>'<article class="'+(p.tight?"tight":"")+'"><main>'+p.blocks.map(block).join("")+"</main></article>").join("");
  const style=fs.readFileSync(path.join(__dirname,"../assets/discussion.css"),"utf8");
  const fontcss=cssPath?'<link rel="stylesheet" href="'+pathToFileURL(cssPath).href+'">':"";
  const htmlPath=path.join(path.dirname(specPath),"paper.html");
  const html='<!doctype html><html lang="'+esc(spec.lang)+'"><head><meta charset="utf-8"><title>'+esc(spec.title)+'</title>'+fontcss+'<style>'+style+'</style></head><body class="pdf">'+content+'</body></html>';
  fs.writeFileSync(htmlPath,html);
  const channel=process.env.OIK_BROWSER || (process.platform==="win32"?"chrome":"chromium");
  const browser=await chromium.launch({channel,headless:true,args:["--disable-background-networking","--no-first-run"]});
  try{
    const page=await browser.newPage({offline:true,viewport:{width:816,height:1056}});
    await page.emulateMedia({media:"print"});
    await page.goto(pathToFileURL(htmlPath).href);
    const layout=await page.evaluate(async()=>{
      await document.fonts.ready;
      await Promise.all([...document.images].map(i=>i.decode()));
      const problems=[];
      const bounds=[...document.querySelectorAll("main")].map((m,i)=>{
        const rect=m.getBoundingClientRect(), top=m.parentElement.getBoundingClientRect().top;
        const end=(rect.bottom-top)*.75;
        if(end>732)problems.push("p."+(i+1)+" bottom "+end.toFixed(1));
        for(const el of m.querySelectorAll("p, h1, h2, h3, .expression, .inline, table, .num, pre, figure, img, td, th")){
          const r=el.getBoundingClientRect();
          if(r.width && (r.left<rect.left-1 || r.right>rect.right+1 || el.scrollWidth>el.clientWidth+2))
            problems.push("p."+(i+1)+" wide "+el.tagName+" "+el.textContent.slice(0,35));
        }
        for(const eq of m.querySelectorAll(".equation")){
          const num=eq.querySelector(".num");
          if(num.textContent && eq.querySelector(".expression").getBoundingClientRect().right+9>num.getBoundingClientRect().left)
            problems.push("formula meets number "+num.textContent);
        }
        return Math.round(end*10)/10;
      });
      return {bounds,problems};
    });
    console.log(JSON.stringify(layout));
    if(layout.problems.length)throw Error("Adjust the indicated page breaks or display widths.");
    await page.pdf({path:target,format:"Letter",printBackground:true,preferCSSPageSize:true,tagged:false,outline:false});
  } finally {await browser.close();}
}
main().catch(err=>{console.error(err.message);process.exitCode=1;});

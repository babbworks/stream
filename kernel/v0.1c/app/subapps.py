"""Sub-apps: separate local programs shown below the top bar.

A sub-app runs on its own port, so it has its own origin: it cannot read this page,
its token or the logs. Nothing is added unless the server is started with --subapp.
"""
from urllib.parse import urlsplit


def parse(spec):
    """'Title=http://127.0.0.1:PORT/...' -> {'title', 'url'}; loopback only."""
    title, sep, url = spec.partition("=")
    parts = urlsplit(url)
    if not (sep and title.strip() and parts.scheme == "http"
            and parts.hostname in ("127.0.0.1", "localhost") and parts.port and not parts.username):
        raise ValueError(f"--subapp needs Title=http://127.0.0.1:PORT/ , not {spec!r}")
    return {"title": title.strip(), "url": url}


def frame_policy(apps):
    """The extra Content-Security-Policy text that lets the page show these, and only these."""
    origins = sorted({"{0.scheme}://{0.netloc}".format(urlsplit(a["url"])) for a in apps})
    return f"; frame-src 'self' {' '.join(origins)}" if origins else ""


SNIPPET = """<style>.top{position:sticky;top:0;z-index:30;background:var(--paper)}.panel{top:var(--nav-h,3.4rem)}
#subapp-frame{display:block;width:100%;height:calc(100vh - var(--nav-h,3.4rem));border:0;border-top:1px solid var(--line)}
body.in-subapp{overflow:hidden}body.in-subapp main,body.in-subapp .panel{display:none!important}
#service-menu [data-subapp]+button:not([data-subapp]){border-top:1px solid var(--line)}</style>
<script>(async()=>{const top=document.querySelector('.top'),menu=document.getElementById('service-menu'),label=document.getElementById('writer-tab-label');if(!top||!menu||!label)return;
let apps=[];try{apps=(await(await fetch('/api/subapps',{headers:{'X-Stream-Token':'__STREAM_TOKEN__'}})).json()).subapps||[]}catch(e){return}if(!apps.length)return;
let frame=null,current=null,before='';
const address=a=>{const u=new URL(a.url),t=document.documentElement.dataset.theme;if(t)u.searchParams.set('theme',t);return u.href};
const show=a=>{document.documentElement.style.setProperty('--nav-h',top.offsetHeight+'px');if(!frame){frame=document.createElement('iframe');frame.id='subapp-frame';frame.setAttribute('sandbox','allow-scripts allow-same-origin allow-forms allow-modals allow-downloads');top.after(frame)}
if(current!==a){frame.src=address(a);frame.title=a.title}if(!current)before=label.textContent;current=a;frame.hidden=false;document.body.classList.add('in-subapp');label.textContent=a.title;menu.closest('details').open=false;sessionStorage.setItem('stream.subapp',a.title)};
const hide=()=>{if(!current)return;if(label.textContent===current.title)label.textContent=before;current=null;frame.hidden=true;frame.removeAttribute('src');document.body.classList.remove('in-subapp');sessionStorage.removeItem('stream.subapp')};
const list=()=>{for(const a of apps){if([...menu.children].some(c=>c.dataset.subapp===a.title))continue;const b=document.createElement('button');b.dataset.subapp=a.title;b.textContent=a.title;b.onclick=()=>show(a);menu.prepend(b)}};
list();new MutationObserver(list).observe(menu,{childList:true}); // the page rebuilds this menu when its registry loads
top.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.dataset.subapp)return;if(b.dataset.themeChoice!==undefined){if(current)frame.src=address(current);return}hide()});
const last=apps.find(a=>a.title===sessionStorage.getItem('stream.subapp'));if(last)show(last)})()</script>"""

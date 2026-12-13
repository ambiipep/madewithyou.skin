"""ONE-OFF (used Dec 12, 2026 to create the redesigned index.html; it expects the pre-redesign markup, now in assets/archive/index-before-redesign-2026-12-12.html). Builds preview.html (editorial panel redesign) from index.html: new layout + CSS, and the original
main <script> (config, series lists S and P, survey, quiz) copied verbatim so nothing functional changes."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
src = (R / 'index.html').read_text()
main_js = re.search(r'<script>\n/\* CONFIG.*?</script>', src, re.S).group(0)
refs = re.search(r'<ol class="refs">.*?</ol>', src, re.S).group(0)
faq = re.search(r'<section><h2>Questions</h2>(.*?)</section>', src, re.S).group(1)
quiz = re.search(r'<div class="q" id="quiz">.*?\n</div>\n', src, re.S).group(0)
head = re.search(r'<head>(.*?)<style>', src, re.S).group(1).replace(
    'https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=Fraunces:opsz,wght@9..144,600;9..144,700&display=swap',
    'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap').replace('#1a120e', '#f6f1e9')

CSS = r"""
:root{--page:#f6f1e9;--ink:#1a120e;--mu2:#74675c;--brown:#8a5434;--gold:#e9c77f;--lime:#e2f28c;--navy:#101a35;--aub:#39234d;
--bg:#f6f1e9;--card:#fffdf9;--tx:#1a120e;--mu:#74675c;--ln:#e4dacb;--ac:#1a120e;--onac:#f9f2e8;--onink:#f9f2e8;color-scheme:light}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:70px}
body{margin:0;background:var(--page);color:var(--ink);font:16px/1.55 Inter,-apple-system,"Helvetica Neue",Arial,sans-serif;padding-bottom:84px;-webkit-font-smoothing:antialiased}
a{color:inherit}
h1,h2,h3{font-weight:600;letter-spacing:-.045em;line-height:1.02;margin:0}
h1 em,h2 em,h3 em{font-style:normal;color:var(--em,var(--brown))}
.wrap{max-width:1180px;margin:0 auto;padding:0 20px}.narrow{max-width:900px;margin:0 auto;padding:0 20px}
/* announcement + nav */
.ann{background:var(--lime);color:var(--ink);font-size:14px;text-align:center;padding:9px 16px}.ann a{font-weight:700;text-decoration:none;background:rgba(26,18,14,.08);border-radius:999px;padding:4px 11px;margin-left:8px;white-space:nowrap}
nav{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--page) 86%,transparent);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px)}
nav .wrap{display:flex;align-items:center;justify-content:space-between;height:62px}
.lg{display:flex;align-items:center;gap:9px;white-space:nowrap;font-weight:700;font-size:17px;letter-spacing:-.03em;text-decoration:none;color:var(--ink)}.lg img{height:24px;width:auto;filter:brightness(0)}
.np{display:flex;gap:8px;align-items:center}.np a{font-size:14px;font-weight:600;text-decoration:none;border-radius:999px;padding:8px 15px;background:#fff;box-shadow:0 1px 6px rgba(26,18,14,.08)}
.np a.k{background:var(--ink);color:var(--page)}@media(max-width:520px){.np a:not(.k){display:none}}
/* hero */
header{padding:30px 0 0}
header h1{font-size:clamp(40px,7.4vw,74px);max-width:13ch}
header .lead{font-size:clamp(17px,2vw,20px);color:var(--mu2);max-width:46ch;margin:16px 0 26px}
.tiles{display:grid;gap:8px;grid-template-columns:1fr}
.big{position:relative;display:block;border-radius:22px;overflow:hidden;min-height:190px;text-decoration:none;color:#fff;background:#2a1d15}
.big img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .8s cubic-bezier(.2,.7,.2,1)}.big:hover img{transform:scale(1.04)}
.big::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(10,8,8,.72),rgba(10,8,8,.15) 60%,transparent)}
.big .t{position:relative;z-index:1;padding:18px 20px;font-size:21px;font-weight:600;letter-spacing:-.03em;line-height:1.15}.big .t em{font-style:normal;color:var(--gold)}
.big .f{position:absolute;z-index:1;left:20px;right:20px;bottom:16px;display:flex;justify-content:space-between;font-size:14px;font-weight:600}
.smalls{display:grid;gap:8px;grid-template-columns:1fr 1fr}
.sm{display:flex;align-items:center;justify-content:space-between;gap:10px;background:#fff;border-radius:18px;padding:14px 14px 14px 16px;text-decoration:none;color:var(--ink);font-weight:600;font-size:15px;letter-spacing:-.02em;line-height:1.2;box-shadow:0 1px 8px rgba(26,18,14,.05);transition:transform .3s}
.sm:hover{transform:translateY(-2px)}.sm em{font-style:normal;color:var(--brown)}.sm img{width:46px;height:46px;border-radius:50%;object-fit:cover;flex:0 0 auto}
.sm .ch{font-size:18px;color:var(--mu2)}
@media(min-width:760px){.tiles{grid-template-columns:1fr 1fr}.smalls{grid-column:1/-1;grid-template-columns:repeat(4,1fr)}.big{min-height:230px}}
#fw{margin:18px 0 0;max-width:520px}.prog{font-size:14px;color:var(--mu2);display:flex;justify-content:space-between}.bar{height:8px;background:var(--ln);border-radius:9px;overflow:hidden;margin:8px 0 6px}.bar i{display:block;height:100%;background:var(--ink);border-radius:9px}
/* panels */
.panel{position:relative;margin:56px 8px 0;border-radius:28px;overflow:hidden;color:#fff;padding:64px 0 54px;isolation:isolate}
@media(min-width:760px){.panel{margin:72px 24px 0;padding:84px 0 64px}}
.panel .bgi{position:absolute;inset:0;z-index:-1}.panel .bgi img{width:100%;height:100%;object-fit:cover}
.panel h2{font-size:clamp(36px,6.2vw,64px)}
.panel .lead{font-size:clamp(16px,1.8vw,19px);opacity:.78;max-width:44ch;margin:16px 0 0}
.panel .fine{font-size:12px;opacity:.62;text-align:center;max-width:70ch;margin:26px auto 0;padding:0 20px}
.btns{display:flex;gap:10px;flex-wrap:wrap;margin-top:24px}
.pb{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:13px 22px;font-weight:600;font-size:15px;text-decoration:none;border:1.5px solid transparent;cursor:pointer}
.pb.g{background:var(--gold);color:var(--ink)}.pb.l{background:var(--lime);color:var(--ink)}.pb.o{border-color:rgba(255,255,255,.55);color:#fff}.pb.d{background:var(--ink);color:var(--page)}
.p-gold{background:radial-gradient(90% 60% at 50% 48%,#c89d5e 0%,#7a5630 35%,#3e2a19 70%,#2a1d14 100%)}
.p-gold .ctr{text-align:center}.p-gold .ctr .lead{margin:16px auto 0}
.p-gold .hero{position:relative;max-width:680px;margin:10px auto 0;aspect-ratio:3/2;-webkit-mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 45%,transparent 100%);mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 45%,transparent 100%)}
.p-gold .hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero canvas{position:absolute;inset:0;width:100%;height:100%;display:block;opacity:0;transition:opacity 1.4s;cursor:grab}.hero.gl canvas{opacity:1}.hero.gl img{opacity:0;transition:opacity 1.4s}
.p-gold{--em:var(--gold)}
.p-navy{background:var(--navy);--em:#43ddeb}
.p-navy .bgi::after,.p-aub .bgi::after,.p-skin .bgi::after{content:"";position:absolute;inset:0}
.p-navy .bgi::after{background:linear-gradient(180deg,rgba(16,26,53,.35),rgba(16,26,53,.55) 40%,#101a35 85%)}
.p-skin{background:#2b1418;--em:#e8a9b7}.p-skin .bgi::after{background:linear-gradient(180deg,rgba(43,20,24,.25),rgba(43,20,24,.7) 45%,#2b1418 90%)}
.p-aub{background:var(--aub);--em:#e8a9b7}.p-aub .bgi::after{background:linear-gradient(180deg,rgba(57,35,77,.55),#39234d 70%)}
/* rails */
.rh{display:flex;align-items:baseline;justify-content:space-between;gap:12px;margin:46px 0 14px}.rh h3{font-size:clamp(22px,2.6vw,28px)}.rh span{font-size:13px;opacity:.75}
.rail{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 20px 10px;margin:0 -20px;scrollbar-width:none}.rail::-webkit-scrollbar{display:none}
.fc{flex:0 0 78%;max-width:300px;scroll-snap-align:start;border-radius:22px;padding:16px 18px 20px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);min-height:330px;display:flex;flex-direction:column;color:#fff;text-decoration:none}
.fc .tags{display:flex;gap:6px;padding-bottom:12px;border-bottom:1px solid rgba(255,255,255,.16)}
.tag{font-size:11px;font-weight:700;border-radius:999px;padding:4px 9px;background:rgba(255,255,255,.14)}.tag.y{background:var(--lime);color:var(--ink)}
.fc h4{font-size:24px;font-weight:600;letter-spacing:-.035em;margin:14px 0 4px}.fc p{margin:0;font-size:14px;opacity:.75;line-height:1.4}
.fc img{width:78%;margin:auto auto 0;display:block}
@media(min-width:760px){.fc{flex-basis:23.5%}}
/* series strips (rendered by the main script) */
.sr{margin-top:6px}.srh{display:none}
.strip{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 20px 12px;margin:0 -20px;scrollbar-width:none}.strip::-webkit-scrollbar{display:none}
.pc{flex:0 0 44%;max-width:230px;scroll-snap-align:start;text-decoration:none;color:#fff}
.pc .im{position:relative;aspect-ratio:4/5;border-radius:18px;overflow:hidden;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14)}
.pc img{display:block;width:100%;height:100%;object-fit:cover;transition:transform .5s}.pc:hover img{transform:scale(1.04)}
.pc.lk .im{display:grid;place-items:center;text-align:center;padding:16px;backdrop-filter:blur(8px)}
.pc.lk .im b{display:block;font-size:44px;font-weight:600;letter-spacing:-.04em;opacity:.45}.pc.lk .im small{display:block;margin-top:6px;font-size:12px;opacity:.7}
.pc p{margin:10px 2px 0;font-size:15px;font-weight:600;letter-spacing:-.02em;line-height:1.25}.pc p span{display:block;font-weight:400;font-size:13px;opacity:.72;margin-top:2px}.pc p em{font-style:normal}
.pc p .tg2{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.02em;background:var(--lime);color:var(--ink);border-radius:999px;padding:3px 8px;margin-bottom:6px}
@media(min-width:760px){.pc{flex-basis:18.5%}}
.live{display:inline-flex;align-items:center;gap:6px}.live i{width:7px;height:7px;border-radius:50%;background:var(--lime)}
/* community */
.duo{display:grid;gap:10px;margin-top:30px}@media(min-width:860px){.duo{grid-template-columns:1fr 1fr}}
.q,.steps{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.14);border-radius:24px;padding:22px;--bg:rgba(255,255,255,.06);--card:transparent;--tx:#fff;--mu:rgba(255,255,255,.7);--ln:rgba(255,255,255,.22);--ac:var(--lime);--onac:var(--ink);--ink:#f9f2e8;--onink:#1a120e;color:#fff}
.q h2{font-size:30px;margin:0 0 6px}.step{font-size:12px;letter-spacing:.1em;text-transform:uppercase;opacity:.7;font-weight:600;margin-bottom:10px}
.opt{display:flex;align-items:center;justify-content:space-between;width:100%;text-align:left;background:var(--bg);border:1.5px solid var(--ln);border-radius:16px;padding:16px;margin-top:9px;font:600 16px Inter,sans-serif;color:var(--tx);cursor:pointer;text-decoration:none}
.opt:hover{border-color:var(--tx)}.opt span{color:var(--ac);font-size:19px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}.chip{border:1.5px solid var(--ln);background:var(--bg);color:var(--tx);border-radius:999px;padding:10px 16px;font:600 15px Inter,sans-serif;cursor:pointer}.chip.on{background:var(--ink);color:var(--onink);border-color:var(--ink)}
input{width:100%;padding:15px;border-radius:14px;border:1.5px solid var(--ln);background:var(--bg);color:var(--tx);font:400 16px Inter,sans-serif;margin:12px 0}
.back{background:none;border:0;color:var(--mu);font:600 14px Inter,sans-serif;cursor:pointer;padding:0 0 12px}
.scr{display:none}.scr.on{display:block}.sub{color:var(--mu)}
.btn{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;border:0;border-radius:999px;padding:16px 24px;font:600 16px Inter,sans-serif;cursor:pointer;text-decoration:none;background:var(--ink);color:var(--onink)}.btn.a{background:var(--ac);color:var(--onac)}
.steps h3{font-size:28px;margin:0 0 16px}.stp{display:flex;gap:14px;align-items:flex-start;padding:14px 0;border-top:1px solid rgba(255,255,255,.14)}
.stp b{flex:0 0 34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--lime);color:#1a120e;font-size:15px}
.stp h4{margin:0;font-size:18px;letter-spacing:-.02em;font-weight:600}.stp p{margin:2px 0 0;font-size:14px;opacity:.72}
.steps #fw .prog{color:rgba(255,255,255,.75)}.steps #fw .bar{background:rgba(255,255,255,.18)}.steps #fw .bar i{background:var(--lime)}
/* light sections */
section.l{padding:72px 0 0}section.l h2{font-size:clamp(34px,5.4vw,56px);margin:0 0 14px}
section.l .lead{font-size:18px;color:var(--mu2);max-width:50ch;margin:0 0 22px}
.bw{background:#fff;border-radius:26px;padding:22px;box-shadow:0 2px 18px rgba(26,18,14,.06);max-width:640px}
.bw .bar{margin:0 0 18px}.bw .bar i{background:var(--ink)}.bw h3{font-size:24px;letter-spacing:-.03em;line-height:1.15;margin:0 0 6px}.bw .hint{color:var(--mu2);font-size:14px;margin:0 0 6px}
.bw .opt{font-size:16px;padding:15px 16px;--bg:#faf6ef;--ln:#e4dacb;--tx:#1a120e}.bw .opt span{color:var(--brown)}.bw .opt.on{border-color:var(--ink);background:#f1e9dc}
.bw .nav{display:flex;gap:10px;margin-top:16px}.bw .nav .btn{flex:1}.bw .btn.a{background:var(--ink);color:#fff}
.bw input{--bg:#faf6ef;--ln:#e4dacb;--tx:#1a120e}.bw label.ck{display:flex;gap:10px;align-items:flex-start;font-size:14px;color:var(--mu2);margin:12px 0}.bw label.ck input{width:20px;height:20px;margin:2px 0 0;flex:0 0 auto;accent-color:var(--ink)}
.bw .err{color:#b4442a;font-size:14px;min-height:20px;margin:6px 0 0}.bw .back{color:var(--mu2)}
.note{border-left:3px solid var(--brown);padding:2px 0 2px 14px;color:var(--mu2);margin-top:16px;font-size:15px;max-width:70ch}
.cards{display:grid;gap:10px}@media(min-width:760px){.cards{grid-template-columns:repeat(3,1fr)}.cards.two{grid-template-columns:1fr 1fr}}
.c{background:#fff;border-radius:22px;padding:22px;box-shadow:0 1px 10px rgba(26,18,14,.05)}.c h3{font-size:22px;margin:0 0 8px}.c p{margin:0;color:var(--mu2);font-size:15px}
a.as{color:var(--brown);font-weight:800;text-decoration:none;vertical-align:super;font-size:.75em}.panel a.as{color:var(--em)}
.chain{margin:6px -20px 18px;position:relative}.chain canvas{display:block;width:100%;height:190px}.chain p{margin:0 20px;font-size:13px;color:var(--mu2)}
details{border-bottom:1px solid var(--ln);padding:18px 0}summary{font-weight:600;font-size:18px;letter-spacing:-.02em;cursor:pointer}details p{color:var(--mu2);margin:10px 0 0}
.refs{font-size:13px;color:var(--mu2);padding-left:18px}.refs li{margin:8px 0}.refs a{color:var(--brown);word-break:break-all}
footer{padding:56px 0 24px;font-size:13px;color:var(--mu2)}
.fix{position:fixed;left:0;right:0;bottom:0;padding:12px 20px calc(12px + env(safe-area-inset-bottom,0px));z-index:19;pointer-events:none}.fix .btn{max-width:420px;margin:0 auto;pointer-events:auto;background:var(--ink);color:#fff;box-shadow:0 8px 30px rgba(26,18,14,.25)}
[hidden]{display:none!important}
.sp{position:fixed;left:0;top:0;height:3px;width:100%;transform-origin:0 50%;transform:scaleX(0);background:var(--brown);z-index:30;pointer-events:none}
/* motion */
.mo .rv{opacity:0;transform:translateY(30px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1);transition-delay:var(--d,0s)}
.mo .rv.in{opacity:1;transform:none}
.mo .panel{transform:scale(.97);transition:transform 1s cubic-bezier(.2,.7,.2,1)}.mo .panel.in{transform:none}
.mo .rail>*,.mo .strip>*{opacity:0;transform:translateX(50px);transition:opacity .7s,transform .8s cubic-bezier(.2,.7,.2,1);transition-delay:calc(.15s + var(--i,0)*80ms)}
.mo .in .rail>*,.mo .in .strip>*{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""

BODY = f"""
<div class="sp" id="sp" aria-hidden="true"></div>
<div class="ann">Peptides, decoded: a new science post every day <a href="#decoded">Start with Day 1 →</a></div>
<nav><div class="wrap"><a class="lg" href="#top" id="top"><img src="assets/brand/logo-mark.png" alt="" height="24"><span id="bn"></span></a>
<div class="np"><a href="#build">Help build it</a><a class="k" id="ign" target="_blank" rel="noopener">Instagram</a></div></div></nav>

<header><div class="wrap">
<h1 class="rv">Skincare that starts <em>with you.</em></h1>
<p class="lead rv">Peptide-led skincare for Indian skin, built with its community. No product yet and no brand name: at 10,000 followers, you choose it.</p>
<div class="tiles rv">
<a class="big" href="#decoded"><img src="assets/web/tile-chain.jpg" alt=""><div class="t">Learn the science,<br><em>one post a day</em></div><div class="f"><span>Peptides, decoded</span><span>›</span></div></a>
<a class="big" href="#build"><img src="assets/web/tile-cells.jpg" alt=""><div class="t">Tell us what<br><em>your skin needs</em></div><div class="f"><span>2-minute survey</span><span>›</span></div></a>
<div class="smalls">
<a class="sm" href="#skin"><span>Skin, <em>decoded</em></span><img src="assets/web/th-collagen.jpg" alt=""></a>
<a class="sm" href="#families"><span>Four peptide <em>jobs</em></span><img src="assets/web/th-chain.jpg" alt=""></a>
<a class="sm" href="#join"><span>Help <em>name it</em></span><img src="assets/web/th-cells.jpg" alt=""></a>
<a class="sm" href="#why"><span>Why <em>peptides?</em></span><img src="assets/web/th-receptor.jpg" alt=""></a>
</div></div>
</div></header>

<div class="panel p-gold" id="decoded"><div class="wrap">
<div class="ctr"><h2 class="rv">One molecule family.<br><em>The whole brand.</em></h2>
<div class="hero"><img src="assets/brand/hero.jpg" alt="A glowing golden peptide molecule" width="1200" height="800"><canvas id="mol" aria-hidden="true"></canvas></div>
<p class="lead rv">Peptides are short chains of amino acids that act as signals for skin cells<a class="as" href="#r9">*</a>. For 21 days we’re decoding them, one plain-English post at a time.</p>
<div class="btns rv" style="justify-content:center"><a class="pb g" href="#pstrip">See what’s coming</a><a class="pb o" id="ig1b" target="_blank" rel="noopener">Follow the series</a></div></div>
<div class="rh"><h3>Peptides, decoded</h3><span><span class="live" id="prl"><i></i></span> <span id="prc"></span></span></div>
<div class="sr"><div class="strip" id="pstrip" role="list"></div></div>
<p class="fine">Educational content, not medical advice. There’s no product yet and nothing here is for sale.</p>
</div></div>

<div class="panel p-navy" id="families"><div class="bgi"><img src="assets/web/panel-fibroblast.jpg" alt=""></div><div class="wrap">
<h2 class="rv">Four families.<br><em>Four different jobs.</em></h2>
<p class="lead rv">“Peptide” on a label isn’t one ingredient. Researchers group skincare peptides by how they’re proposed to work<a class="as" href="#r9">*</a>.</p>
<div class="btns rv"><a class="pb l" href="#decoded">Start the series</a><a class="pb o" href="#why">Why peptides?</a></div>
<div class="rh"><h3>The four groups</h3><span>3D and line art made by us</span></div>
<div class="rail">
<div class="fc"><div class="tags"><span class="tag y">Part 1</span><span class="tag">Live</span></div><h4>Signal</h4><p>Designed to resemble the messages that tell skin cells to build.</p><img src="assets/web/fam1.png" alt=""></div>
<div class="fc"><div class="tags"><span class="tag y">Part 2</span><span class="tag">Coming soon</span></div><h4>Carrier</h4><p>Carry a passenger, like copper, to where it’s used.</p><img src="assets/web/fam2.png" alt=""></div>
<div class="fc"><div class="tags"><span class="tag y">Part 3</span><span class="tag">Coming soon</span></div><h4>Neurotransmitter-inhibitor</h4><p>Studied for the signals linked to expression lines.</p><img src="assets/web/fam3.png" alt=""></div>
<div class="fc"><div class="tags"><span class="tag y">Part 4</span><span class="tag">Coming soon</span></div><h4>Enzyme-inhibitor</h4><p>Studied for the enzymes that break skin’s support network down.</p><img src="assets/web/fam4.png" alt=""></div>
</div>
<p class="fine">A group describes how a peptide is proposed to work, not how well any product works. Educational content, not medical advice.</p>
</div></div>

<div class="panel p-skin" id="skin"><div class="bgi"><img src="assets/web/panel-collagen.jpg" alt=""></div><div class="wrap">
<h2 class="rv">Your skin,<br><em>decoded.</em></h2>
<p class="lead rv">Seven parts, from the dead top layer to the springy mattress underneath and how skin cells talk.</p>
<div class="rh"><h3>Skin, decoded</h3><span><span class="live" id="srl"><i></i></span> <span id="src"></span></span></div>
<div class="sr"><div class="strip" id="strip" role="list"></div></div>
</div></div>

<div class="panel p-aub" id="join"><div class="bgi"><img src="assets/web/panel-receptor.jpg" alt=""></div><div class="wrap">
<h2 class="rv">Built with you.<br><em>Named by you.</em></h2>
<div class="duo">
{quiz}
<div class="steps"><h3>How we’re building it</h3>
<div class="stp"><b>1</b><div><h4>Listen</h4><p>You tell us your concerns, climate and routine.</p></div></div>
<div class="stp"><b>2</b><div><h4>Explain</h4><p>We decode the science in plain words, with sources.</p></div></div>
<div class="stp"><b>3</b><div><h4>Co-create</h4><p>You vote on textures, fragrance, packaging and price.</p></div></div>
<div class="stp"><b>4</b><div><h4>Name it</h4><p>At 10,000 followers, you vote on the brand name.</p></div></div>
<div id="fw"><div class="prog"><b id="fc"></b><span>name vote at 10,000</span></div><div class="bar"><i id="fb"></i></div></div>
</div></div>
</div></div>

<div class="narrow">
<section class="l" id="build"><h2 class="rv">Let’s build it <em>together.</em></h2>
<p class="lead rv">Quick taps, about two minutes. Your answers shape what we make first, and who we make it for.</p>
<div class="bw rv" id="bw"><div class="prog"><span id="bq"></span><span id="bp"></span></div><div class="bar"><i id="bb" style="width:2%"></i></div><div id="bs"></div><p class="err" id="be" aria-live="polite"></p><div class="nav"><button class="back" id="bk">← Back</button><button class="btn a" id="bn2">Next</button></div></div>
<p class="note">For adults 18 and over. Your answers and email are used only to ask for your input on this brand and send updates. Never sold or shared. Reply “stop” to any email to be removed.</p></section>

<section class="l" id="why"><h2 class="rv">Why we’re starting with <em>peptides</em></h2>
<figure class="chain"><canvas id="chain" aria-hidden="true"></canvas><p>A peptide is a short chain of amino acids that acts as a signal for skin cells<a class="as" href="#r9">*</a>. Illustration, not to scale.</p></figure>
<div class="cards">
<div class="c rv"><h3>Gentle first</h3><p>On deeper skin tones, irritation can leave dark marks<a class="as" href="#r5">*</a>. Peptides were well tolerated in clinical testing<a class="as" href="#r8">*</a>.</p></div>
<div class="c rv"><h3>Builders, not bleach</h3><p>Peptides are signalling molecules that tell skin cells to support structure and repair<a class="as" href="#r9">*</a>.</p></div>
<div class="c rv"><h3>Paired with proven partners</h3><p>We plan to combine peptides with niacinamide, which improved melasma in a randomized trial<a class="as" href="#r7">*</a>, and daily sunscreen.</p></div></div>
<div class="note"><b>What we won’t claim:</b> peptides aren’t proven to beat retinoids or niacinamide for pigmentation, and results take weeks. Most peptide trials were in lighter skin<a class="as" href="#r8">*</a>. We want to help change that, with you.</div></section>

<section class="l"><h2 class="rv">The gap we’re closing</h2>
<div class="cards two"><div class="c rv"><h3>80%+</h3><p>of women in a four-city Indian study showed uneven skin colour on the face<a class="as" href="#r1">*</a>.</p></div>
<div class="c rv"><h3>Lighter-skin bias</h3><p>Dermatology trials and guidelines have largely been developed in lighter skin tones<a class="as" href="#r2">*</a>.</p></div></div></section>

<section class="l"><h2 class="rv">Questions</h2>{faq}</section>
<section class="l"><h2 class="rv">Sources</h2>{refs}</section>
<footer>Educational content, not medical advice. Product claims are cosmetic. Not affiliated with any other brand. © <span id="yr"></span></footer>
</div>
<div class="fix"><a class="btn a" id="ig3" target="_blank" rel="noopener"></a></div>
"""

MOTION = """<script>
/* MOTION (redesign): reveal on scroll, panel scale-in, progress bar. Off for reduced motion. */
(function(){var d=document.documentElement,q=function(s){return [].slice.call(document.querySelectorAll(s))};
try{var b=document.getElementById("ig1b");if(b)b.href=IG}catch(e){}
if(!d.classList.contains("mo"))return;
try{q(".rail,.strip").forEach(function(r){[].forEach.call(r.children,function(c,i){c.style.setProperty("--i",i)})});
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}})},{rootMargin:"0px 0px -8% 0px",threshold:.08});
q(".rv,.panel,.sr,.rail").forEach(function(e){io.observe(e)});q(".panel .wrap").forEach(function(e){io.observe(e)});
var sp=document.getElementById("sp"),t=false;function f(){t=false;var H=d.scrollHeight-innerHeight;sp.style.transform="scaleX("+(H>0?scrollY/H:0)+")"}
addEventListener("scroll",function(){if(!t){t=true;requestAnimationFrame(f)}},{passive:true});f();
}catch(e){d.classList.remove("mo")}})();
</script>"""

html = ('<!DOCTYPE html>\n<html lang="en"><head>' + head + '<style>' + CSS + '</style>\n'
        '<script>try{if(!matchMedia("(prefers-reduced-motion: reduce)").matches&&"IntersectionObserver"in window)document.documentElement.classList.add("mo")}catch(e){}</script>\n'
        '</head><body>' + BODY + main_js + '\n' + MOTION +
        '\n<script src="assets/js/chain.js"></script>\n<script type="module" src="assets/js/molecule.js"></script>\n</body></html>\n')
(R / 'preview.html').write_text(html)
print('ok', len(html))

// NODE_PATH=$(npm root -g) node marketing/link-covers-2026-12/make.js : makes the two pictures shown when a link is shared (assets/og/home.jpg, assets/og/request-course.jpg)
const { chromium } = require('playwright'), path = require('path'), R = path.join(__dirname, '../..'), F = 'file://' + R + '/';
const font = (n, f, w, s) => `@font-face{font-family:${n};src:url(${F}marketing/ten-new-courses-2026-12/source/fonts/${f}.ttf);font-weight:${w};font-style:${s || 'normal'}}`;
const base = `<base href="${F}"><style>${font('D', 'DM', 400)}${font('D', 'DMB', 700)}${font('Fr', 'FrB', 600)}${font('Fr', 'FrI', 600, 'italic')}
*{margin:0;box-sizing:border-box}body{width:1200px;height:630px;overflow:hidden;position:relative;font-family:D;color:#1A1814;background:#FAF8F4;border-top:10px solid;border-image:linear-gradient(90deg,#305D85,#0D8C4F 55%,#79C24C) 1}
.logo{display:flex;align-items:center;gap:16px;font:700 24px/1 D;letter-spacing:4px;color:#305D85}.logo img{height:62px}.logo small{display:block;font-size:15px;letter-spacing:5px;color:#0D8C4F;margin-top:7px}
h1{font:600 74px/1.06 Fr;letter-spacing:-2px}em{color:#0D8C4F}.url{font-size:25px;color:#57524A}</style>`;
const logo = `<div class="logo"><img src="assets/logo.svg"><div>THE MENTORINE<small>SCHOOL</small></div></div>`;
const shot = n => `<img src="assets/buildfirst/${n}.jpg">`;
const pages = {
  home: `${base}<style>.l{position:absolute;left:60px;top:46px;bottom:44px;width:600px;display:flex;flex-direction:column;justify-content:space-between}
    .t{display:flex;gap:14px;margin-top:30px}.t b{font-size:27px;padding:13px 24px;border-radius:99px;background:#0D8C4F;color:#fff}.t b+b{background:#305D85}
    .r{position:absolute;right:-70px;top:-150px;display:flex;gap:20px;transform:rotate(7deg)}.r div{display:flex;flex-direction:column;gap:20px}.r div:nth-child(2){margin-top:-90px}
    .r img{width:270px;height:300px;object-fit:cover;object-position:top;border-radius:18px;box-shadow:0 14px 34px rgba(26,24,20,.2)}</style>
    <div class="r"><div>${shot('frontend')}${shot('brand')}${shot('dataanalyst')}</div><div>${shot('video')}${shot('threed')}${shot('mobile')}${shot('motion')}</div></div>
    <div class="l">${logo}<div><h1>Your gateway to a <em>remote career.</em></h1><div class="t"><b>60+ courses</b><b>First 7 days free</b></div></div><div class="url">thementorineschool.com</div></div>`,
  'request-course': `${base}<style>.l{position:absolute;inset:46px 60px 44px;display:flex;flex-direction:column;justify-content:space-between}h1{font-size:104px}
    .box{display:flex;align-items:center;height:92px;width:700px;border:3px solid #305D85;border-radius:16px;background:#fff;padding:0 28px;font-size:35px;color:#57524A}.box i{width:3px;height:44px;background:#0D8C4F;margin-right:14px}
    .s{display:flex;align-items:center;gap:16px}.s b{display:grid;place-items:center;width:78px;height:78px;border-radius:99px;background:#0D8C4F;color:#fff;font-size:34px}.s b:nth-child(4){width:auto;padding:0 34px;background:#305D85;margin-left:6px}.s span{font-size:29px;margin-left:16px;color:#1A1814}
    .f{display:flex;justify-content:space-between;align-items:center}</style>
    <div class="l"><div class="f">${logo}<div class="url">thementorineschool.com</div></div><h1>Which course<br>should we <em>add?</em></h1><div class="box"><i></i>Type the course you want</div>
    <div class="s"><b>1</b><b>2</b><b>3</b><b>Live</b><span>3 partners bring a course live</span></div></div>` };
(async () => { const b = await chromium.launch(), fs = require('fs');
  await Promise.all(Object.entries(pages).map(async ([n, h]) => { const p = await b.newPage({ viewport: { width: 1200, height: 630 } }), f = path.join(__dirname, n + '.tmp.html'); fs.writeFileSync(f, '<!DOCTYPE html><meta charset="utf-8">' + h);
    await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: R + '/assets/og/' + n + '.jpg', type: 'jpeg', quality: 88 }); fs.unlinkSync(f); }));
  await b.close(); })();

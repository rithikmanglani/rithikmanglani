from pathlib import Path
import math, os, json, urllib.request

def svg(height):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 {height}" width="960" height="{height}" font-family="monospace" fill="#eef4f3">
<style>
@keyframes enter{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:translateY(0)}}}}
@keyframes seek{{to{{transform:translateX(872px)}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style><rect width="960" height="{height}" rx="20" fill="#10151b"/>'''

mint='#64f3c1'
muted='#a3b3c3'
def label(x,y,msg,size=16,color=muted,delay=0):
    return f'<text xml:space="preserve" x="{x}" y="{y}" font-size="{size}" fill="{color}" style="animation:enter .42s {delay}s both">{msg}</text>'

def hero():
    s=svg(405)+label(40,42,'▶  RITHIK / EDIT SUITE',15,mint)+label(763,42,'SEQ 01   •   24 FPS',14)
    s+='<path stroke="#303c48" d="M40 62H920"/>'
    for i,row in enumerate(Path('portrait.txt').read_text().splitlines()):
        s+=label(28,80+i*3.4,row.translate(str.maketrans(' .:;=+*ox%#@','   .:+o%#@@@')),3.92,mint,round(i*.017,3))
    s+=label(383,107,'$ whoami',17,mint,.2)
    s+='<text x="380" y="162" font-family="Arial,sans-serif" font-weight="700" font-size="53" letter-spacing="-2" style="animation:enter .5s .3s both">Rithik Manglani</text>'
    s+=label(383,199,'Video editor &amp; creative developer',21,'#f8fafc',.45)
    s+=label(383,237,'500+ podcast shorts edited',17,muted,.6)+label(383,263,'Next.js  /  TypeScript  /  GSAP',17,muted,.75)
    for x,width,c in [(40,160,mint),(204,225,'#a79afa'),(433,110,mint),(547,218,'#a79afa'),(769,151,mint)]:
        s+=f'<rect x="{x}" y="308" width="{width}" height="21" fill="{c}" rx="4"/>'
    for i in range(218):
        h=2+abs(math.sin(i*.17)*math.cos(i*.057))*14
        s+=f'<path stroke="#71a6b8" stroke-width="2" d="M{42+i*4} {354-h:.1f}v{2*h:.1f}"/>'
    return s+'<path fill="#ffc27c" stroke="#ffc27c" stroke-width="2" d="M44 299v78M38 294h12l-6 8Z" style="animation:seek 9s linear infinite"/></svg>'

def graph(weeks):
    s=svg(198)+label(40,39,'GITHUB  /  CONTRIBUTIONS',15,mint)+label(777,39,'LAST 52 WEEKS',14)
    for x,week in enumerate(weeks[-52:]):
        for day in week['contributionDays']:
            y,n=day['weekday'],day['contributionCount']
            color=['#25313d','#22584d','#2a9274','#42cfa1',mint][min(4,n)]
            s+=f'<rect x="{40+x*17}" y="{59+y*17}" width="14" height="14" rx="3" fill="{color}" style="animation:enter .3s {(x+y)*.019:.3f}s both"><title>{day["date"]} · {n}</title></rect>'
    return s+'</svg>'

if __name__=='__main__':
    Path('studio.svg').write_text(hero())
    if os.getenv('GH_TOKEN'):
        query='{user(login:"rithikmanglani"){contributionsCollection{contributionCalendar{weeks{contributionDays{date weekday contributionCount}}}}}}'
        req=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':query}).encode(),{'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
        with urllib.request.urlopen(req,timeout=30) as response:
            weeks=json.load(response)['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
        assert len(weeks)>=52
        Path('activity.svg').write_text(graph(weeks))
        readme=Path('README.md')
        readme.write_text(readme.read_text().replace('<!-- calendar -->','![GitHub contributions](activity.svg)'))

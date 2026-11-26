import random, sys
from html import escape as e
out = sys.argv[1]
C = dict(text='#cdd6f4', sub='#a6adc8', s2='#585b70', s1='#45475a', s0='#313244', base='#1e1e2e', mantle='#181825', crust='#11111b',
         green='#a6e3a1', lav='#b4befe', mauve='#cba6f7', blue='#89b4fa', rose='#f5e0dc', peach='#fab387', yellow='#f9e2af', pink='#f5c2e7', red='#f38ba8', teal='#94e2d5')
CSS = f'''text{{font-family:"JetBrains Mono","Fira Code",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;fill:{C['text']}}}
.m{{fill:{C['sub']}}} .s{{font-size:12px}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}'''

def svg(w, h, title, body, css=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">\n'
            f'<title id="t">{e(title)}</title>\n<style>{CSS}\n{css}</style>\n{body}</svg>\n')

def pane(w, h, label, color):
    return (f'<rect width="{w}" height="{h}" rx="10" fill="{C["mantle"]}"/>\n'
            f'<rect x="6" y="14" width="{w-12}" height="{h-22}" fill="{C["base"]}" stroke="{color}"/>\n'
            f'<rect x="18" y="6" width="{len(label)*7.3+14:.0f}" height="16" fill="{C["base"]}"/>\n'
            f'<text x="24" y="18" class="s" fill="{color}" style="fill:{color}">{e(label)}</text>\n')

def write(name, s): open(f'{out}/{name}', 'w').write(s)

L = {
 'it': dict(proj='progetti', homelab_t='Homelab: tre nodi con LED accesi, pacchetti verso una casa che accende le luci',
   proj_t='Supernote che disegna e manda lo schermo al PC via socat', kb_t='Tastiera split Moonlander con tasti che si premono e cambio di layer',
   crab_t='Un granchio Rust che attraversa la barra di stato', online='3/3 nodi online', lights='luci: auto',
   layers=('layer 0 · base', 'layer 1 · gaming'), rust='in questo periodo: Rust', os_t='Grafo git: branch che si staccano da main e rientrano con un merge', merged='PR accettate',
   choices=[('human', 'Umano', 'entra nel mondo 3D', 'green'), ('recruiter', 'Recruiter', 'CV in 30 secondi', 'blue'), ('agent', 'AI Agent', 'agent.md · llms.txt', 'mauve')]),
 'en': dict(proj='projects', homelab_t='Homelab: three nodes with blinking LEDs, packets flowing to a house that turns its lights on',
   proj_t='A Supernote drawing and streaming its screen to the PC over socat', kb_t='Moonlander split keyboard with keys being pressed and a layer switch',
   crab_t='A Rust crab walking across the status bar', online='3/3 nodes online', lights='lights: auto',
   layers=('layer 0 · base', 'layer 1 · gaming'), rust='these days: Rust', os_t='Git graph: branches leaving main and coming back with a merge', merged='merged PRs',
   choices=[('human', 'Human', 'step into the 3D world', 'green'), ('recruiter', 'Recruiter', 'CV in 30 seconds', 'blue'), ('agent', 'AI Agent', 'agent.md · llms.txt', 'mauve')]),
}

for lang, c in L.items():
    # choice buttons, one image each so each can link to its own page
    for i, (slug, label, hint, col) in enumerate(c['choices'], 1):
        b = (f'<rect x="1" y="1" width="268" height="58" rx="8" fill="{C["base"]}" stroke="{C[col]}" stroke-width="1.5"/>\n'
             f'<text x="18" y="27"><tspan fill="{C[col]}" style="fill:{C[col]}">[{i}]</tspan> {e(label)} <tspan class="m">↗</tspan></text>\n'
             f'<text x="18" y="46" class="s m">{e(hint)}</text>\n')
        write(f'choice-{slug}-{lang}.svg', svg(270, 60, f'[{i}] {label}: {hint}', b))

    # 1:homelab
    random.seed(1)
    b = pane(860, 110, '1:homelab', C['green'])
    for n in range(3):
        y = 30 + n * 24
        b += f'<rect x="30" y="{y}" width="190" height="18" rx="3" fill="{C["s0"]}" stroke="{C["s1"]}"/>\n'
        b += f'<text x="40" y="{y+13}" class="s m">node-{n+1}</text>\n'
        for k in range(8): b += f'<rect x="{100+k*7}" y="{y+6}" width="4" height="6" fill="{C["s2"]}"/>\n'
        for k, col in enumerate(('green', 'blue', 'peach')):
            b += f'<circle class="led" cx="{180+k*12}" cy="{y+9}" r="3" fill="{C[col]}" style="animation-duration:{random.uniform(.6,1.8):.2f}s;animation-delay:-{random.uniform(0,2):.2f}s"/>\n'
        b += f'<path d="M220 {y+9} H300 V69 H520" fill="none" stroke="{C["s2"]}" stroke-dasharray="4 4"/>\n'
    for k in range(4):
        b += f'<circle class="pkt" cx="300" cy="69" r="3.5" fill="{C["green"]}" style="animation-delay:-{k*.9:.1f}s"/>\n'
    b += f'<path d="M520 69 L560 36 L600 69 Z" fill="{C["s0"]}" stroke="{C["yellow"]}"/>\n<rect x="530" y="69" width="60" height="28" fill="{C["s0"]}" stroke="{C["yellow"]}"/>\n'
    for k, (x, y) in enumerate(((538, 75), (566, 75), (552, 49))):
        b += f'<rect class="win" x="{x}" y="{y}" width="14" height="11" fill="{C["yellow"]}" style="animation-delay:-{k*1.3:.1f}s"/>\n'
    b += f'<text x="650" y="58" fill="{C["green"]}" style="fill:{C["green"]}">● {e(c["online"])}</text>\n<text x="650" y="82" class="m">⌂ {e(c["lights"])}</text>\n'
    css = (f'.led{{animation:led 1s steps(1) infinite}} @keyframes led{{50%{{opacity:.25}}}}\n'
           f'.pkt{{animation:pkt 3.6s linear infinite}} @keyframes pkt{{from{{transform:translateX(0)}} to{{transform:translateX(220px);opacity:.2}}}}\n'
           f'.win{{animation:win 4s steps(1) infinite}} @keyframes win{{50%{{fill:{C["s1"]}}}}}')
    write(f'sec-homelab-{lang}.svg', svg(860, 110, c['homelab_t'], b, css))

    # 2:progetti, a Supernote drawing a squiggle that also shows up on the monitor
    draw = 'M14 52 C24 20 34 20 40 40 S56 64 64 30 S78 12 84 46'
    b = pane(860, 110, f'2:{c["proj"]}', C['blue'])
    b += f'<rect x="40" y="24" width="74" height="76" rx="6" fill="{C["s0"]}" stroke="{C["text"]}"/>\n<rect x="47" y="31" width="60" height="62" fill="{C["rose"]}"/>\n'
    b += f'<g transform="translate(44 22) scale(.62)"><path class="ink" d="{draw}" fill="none" stroke="{C["crust"]}" stroke-width="3" stroke-linecap="round" pathLength="100"/></g>\n'
    b += f'<path d="M114 62 H460" stroke="{C["s2"]}" stroke-width="2"/>\n<text x="230" y="54" class="s m">socat ⇄ tcp</text>\n'
    for k in range(3): b += f'<rect class="bit" x="120" y="59" width="8" height="6" fill="{C["blue"]}" style="animation-delay:-{k*.7:.1f}s"/>\n'
    b += f'<rect x="460" y="26" width="140" height="66" rx="4" fill="{C["s0"]}" stroke="{C["text"]}"/>\n<rect x="467" y="32" width="126" height="54" fill="{C["crust"]}"/>\n<rect x="515" y="92" width="30" height="6" fill="{C["s1"]}"/>\n'
    b += f'<g transform="translate(482 28) scale(.62)"><path class="ink late" d="{draw}" fill="none" stroke="{C["rose"]}" stroke-width="3" stroke-linecap="round" pathLength="100"/></g>\n'
    b += f'<text x="640" y="58" class="m">Supernote Manta</text>\n<text x="640" y="80" class="s m">→ sn-tcp-tunnel</text>\n'
    css = ('.ink{stroke-dasharray:100;animation:ink 5s ease-in-out infinite} .late{animation-delay:.6s}\n'
           '@keyframes ink{0%{stroke-dashoffset:100}45%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:0;opacity:0}}\n'
           '.bit{animation:bit 2.1s linear infinite} @keyframes bit{to{transform:translateX(330px)}}')
    write(f'sec-projects-{lang}.svg', svg(860, 110, c['proj_t'], b, css))


    # 3:opensource, a git graph: feature branches leave main and merge back
    b = pane(860, 110, '3:opensource', C['teal'])
    b += f'<path d="M30 70 H560" stroke="{C["s2"]}" stroke-width="2"/>\n<text x="30" y="96" class="s m">main</text>\n'
    for k, (x0, col) in enumerate(((50, 'teal'), (210, 'blue'), (370, 'mauve'))):
        d = f'M{x0} 70 C{x0+20} 70 {x0+20} 38 {x0+45} 38 H{x0+105} C{x0+130} 38 {x0+130} 70 {x0+150} 70'
        b += f'<path class="br" d="{d}" fill="none" stroke="{C[col]}" stroke-width="2.5" pathLength="100" style="animation-delay:{k*1.2:.1f}s"/>\n'
        for j in range(3): b += f'<circle cx="{x0+50+j*25}" cy="38" r="4" fill="{C["base"]}" stroke="{C[col]}" stroke-width="2" class="cm" style="animation-delay:{k*1.2+.4+j*.25:.2f}s"/>\n'
        b += f'<circle class="mg" cx="{x0+150}" cy="70" r="6" fill="{C[col]}" style="animation-delay:{k*1.2+1.1:.1f}s"/>\n'
    b += f'<text x="590" y="52"><tspan fill="{C["teal"]}" style="fill:{C["teal"]}">●</tspan> Paca-AI <tspan class="m">· 18 {e(c["merged"])}</tspan></text>\n'
    b += f'<text x="590" y="78"><tspan fill="{C["mauve"]}" style="fill:{C["mauve"]}">●</tspan> Rotaract <tspan class="m">· 35 {e(c["merged"])}</tspan></text>\n'
    css = ('.br{stroke-dasharray:100;animation:br 4.8s ease-in-out infinite both} @keyframes br{0%{stroke-dashoffset:100}40%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:0;opacity:0}}\n'
           '.cm,.mg{animation:pop 4.8s ease-out infinite both} @keyframes pop{0%{opacity:0}8%,90%{opacity:1}100%{opacity:0}}')
    write(f'sec-opensource-{lang}.svg', svg(860, 110, c['os_t'], b, css))

    # 4:moonlander, split keyboard typing on its own
    random.seed(3)
    b = pane(860, 144, '4:moonlander', C['pink'])
    def half(x0, flip):
        s = ''
        for r in range(4):
            for col in range(7):
                x = x0 + (6 - col if flip else col) * 21
                s += f'<rect class="k" x="{x}" y="{28+r*19}" width="18" height="16" rx="3" fill="{C["s0"]}" style="animation-delay:-{random.uniform(0,6):.2f}s"/>\n'
        tx = x0 + (105 if not flip else 0)
        for k in range(3):
            s += f'<rect class="k" x="{tx + k*22}" y="{106 + (k if not flip else 2-k)*3}" width="20" height="14" rx="3" fill="{C["s1"]}" style="animation-delay:-{random.uniform(0,6):.2f}s"/>\n'
        return s
    b += half(60, False) + half(650, True)
    b += f'<text class="l0" x="430" y="68" text-anchor="middle" fill="{C["pink"]}" style="fill:{C["pink"]}">{e(c["layers"][0])}</text>\n'
    b += f'<text class="l1" x="430" y="68" text-anchor="middle" fill="{C["mauve"]}" style="fill:{C["mauve"]}">{e(c["layers"][1])}</text>\n'
    b += f'<text x="430" y="92" text-anchor="middle" class="s m">à è é ì ò ù  ·  ! @ # $ %</text>\n'
    css = (f'.k{{animation:k 6s steps(1) infinite}} @keyframes k{{0%{{fill:{C["pink"]}}}4%{{fill:{C["s0"]}}}}}\n'
           '.l0{animation:l0 8s steps(1) infinite} .l1{opacity:0;animation:l1 8s steps(1) infinite}\n'
           '@keyframes l0{50%{opacity:0}} @keyframes l1{50%{opacity:1}}')
    write(f'sec-moonlander-{lang}.svg', svg(860, 144, c['kb_t'], b, css))

    # footer: tmux status bar with Ferris-ish crab walking across
    crab = (f'<g class="walk"><g class="bob">'
            f'<g stroke="{C["peach"]}" stroke-width="2.5" stroke-linecap="round">'
            + ''.join(f'<path d="M{x} 30 l{d} 9"/>' for x, d in ((-8, -6), (-3, -5), (3, 5), (8, 6))) +
            f'<path d="M-12 22 l-8 -8 M12 22 l8 -8"/></g>'
            f'<circle cx="-21" cy="12" r="5" fill="{C["peach"]}"/><circle cx="21" cy="12" r="5" fill="{C["peach"]}"/>'
            f'<ellipse cx="0" cy="25" rx="16" ry="9" fill="{C["peach"]}"/>'
            f'<circle cx="-5" cy="17" r="2.6" fill="{C["crust"]}"/><circle cx="5" cy="17" r="2.6" fill="{C["crust"]}"/></g></g>\n')
    b = (f'<rect width="860" height="70" rx="10" fill="{C["mantle"]}"/>\n{crab}'
         f'<rect x="6" y="42" width="848" height="22" rx="4" fill="{C["crust"]}"/>\n'
         f'<text x="16" y="58" class="s"><tspan fill="{C["green"]}" style="fill:{C["green"]}">[portfolio]</tspan>  <tspan class="m">0:{"presentati.sh" if lang=="it" else "whoami.sh"}  1:homelab  2:{c["proj"]}  3:opensource  4:moonlander</tspan></text>\n'
         f'<text x="844" y="58" class="s" text-anchor="end" fill="{C["peach"]}" style="fill:{C["peach"]}">{e(c["rust"])} 🦀</text>\n')
    css = ('.walk{transform:translate(430px,0);animation:walk 14s linear -6s infinite} @keyframes walk{from{transform:translate(-40px,0)}to{transform:translate(900px,0)}}\n'
           '.bob{animation:bob .4s steps(2) infinite} @keyframes bob{50%{transform:translateY(-2px)}}')
    write(f'footer-{lang}.svg', svg(860, 70, c['crab_t'], b, css))

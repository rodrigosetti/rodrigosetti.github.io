from pathlib import Path
from html import escape
root=Path('.')
URL='https://rodrigosetti.github.io'
GITHUB='https://github.com/rodrigosetti'
LINKEDIN='https://www.linkedin.com/in/rodrigosetti'
SUBSTACK='https://open.substack.com/pub/rodrigosetti'
projects={
'openenv-openshell':('OpenEnv–OpenShell','AI infrastructure · Python','An experimental provider for running Hugging Face OpenEnv environments inside NVIDIA OpenShell sandboxes, without changing existing training clients. A restricted single-tenant alpha.','A nested geometric structure encloses a computational core.'),
'dbn-cuda':('DBN-CUDA','Deep learning · GPU computing','A GPU-accelerated deep belief network implementation in Python, exploring unsupervised representation learning and neural network training.','Layered networks of interconnected nodes over a geometric chip.'),
'master-plan':('Master Plan','Project algebra · Haskell','A declarative language for describing projects as composable expressions of dependencies, uncertainty, cost and progress. The tool derives execution priorities and renders visual plans.','Architectural building blocks connected by branching dependency pathways.'),
'swagger-test':('Swagger Test','Property-based testing · Haskell','A specification-driven tool that generates valid requests from Swagger API schemas and tests whether responses satisfy their contracts.','Structured paths pass through a geometric verification gate.'),
'json-archetype':('JSON Archetype','Specification languages','A declarative language for describing the invariants of JSON documents, including flexible structures, types, quantities and patterns.','A nested hierarchy of geometric tokens and braces.'),
'stamps':('Stamps','Language design · Racket','A small language for procedural art in which recursive shapes, geometric transformations and probabilistic rules become rich visual compositions.','An intricate recursive botanical rosette composed of printed shapes.'),
'visualforth':('Visual Forth','Virtual machines · Processing','A proof of concept for a two-dimensional Forth virtual machine, where instructions and control flow are arranged spatially on a grid.','A maze of geometric cells, arrows and stacked discs.'),
'recruitr':('Recruitr','Developer tools · Python','An online coding challenge platform using Django, Celery and containerized execution to evaluate submissions in multiple programming languages.','Modular computing containers arranged on an abstract conveyor.'),
'pet-monitor':('Pet Monitor','IoT · Node.js','A connected food bowl prototype that measures consumption and refilling events, tracks eating patterns and sends notifications.','A cat beside a food bowl on an electronic scale.'),
'simvida':('Simvida','Artificial life · Evolution','A digital ecosystem of organisms that compete for resources, reproduce and mutate, built to explore how selection shapes behavior over generations.','Microscopic artificial organisms swim through a textured environment.'),
'corewar':('Core War','Simulation · Python','An implementation of the Memory Array Redcode Simulator, where programs written in an assembly-like language compete inside a shared virtual arena.','Two contrasting geometric patterns meet in an abstract memory arena.'),
'l-systems':('L-Systems','Formal grammars · Geometry','An implementation of Lindenmayer systems that translates symbolic rewriting rules into organic geometric forms and fractal structures.','A finely engraved branching plant structure.'),
'reaction-diffusion':('Reaction–Diffusion','Computational models · C','An implementation of the Gray–Scott reaction–diffusion model, exploring the emergence of complex patterns from local interactions.','Organic patterns of dots and stripes emerge from a textured field.')
}
categories=[
('intelligence','Intelligent systems','Infrastructure and models for the machines we teach to act.',['openenv-openshell','dbn-cuda']),
('languages','Languages & verification','Turning abstract rules into executable, inspectable systems.',['master-plan','swagger-test','json-archetype','stamps','visualforth']),
('systems','Software & physical systems','Tools that connect computation to practical needs.',['recruitr','pet-monitor']),
('experiments','Emergent complexity','Experiments with artificial life, computation, and structures that arise from simple rules.',['simvida','corewar','l-systems','reaction-diffusion'])
]
def head(title,description,path,active):
    # Absolute paths preserve normal navigation on GitHub Pages.
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title><meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#f7f4ec"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}{path}"><meta property="og:image" content="{URL}/portfolio-assets/cover.webp">
<link rel="canonical" href="{URL}{path}"><link rel="icon" href="/portfolio-assets/mark.svg" type="image/svg+xml"><link rel="stylesheet" href="/portfolio-assets/site.css">
</head><body><a class="skip" href="#main">Skip to content</a>
<header class="masthead"><div class="wrap"><a class="wordmark" href="/">Rodrigo Setti.</a><nav aria-label="Main navigation"><ul class="nav">
<li><a href="/#projects" {'aria-current="page"' if active=='projects' else ''}>Projects</a></li><li><a href="/#writing">Writing</a></li><li><a href="/about/" {'aria-current="page"' if active=='about' else ''}>About</a></li><li class="external"><a href="{GITHUB}">GitHub ↗</a></li></ul></nav></div></header>'''
def footer():
    return f'''<footer class="footer"><div class="wrap"><div><a class="wordmark" href="/">Rodrigo Setti.</a><p>Independent projects, research, and writing.</p></div><nav aria-label="Additional links"><a href="{GITHUB}">GitHub ↗</a><a href="{LINKEDIN}">LinkedIn ↗</a><a href="{SUBSTACK}">Substack ↗</a><a href="/archive.html">Blog archive</a></nav></div></footer></body></html>'''
def arrow(url,label='GitHub repository'):
    return f'<a class="arrow-link" href="{url}">{escape(label)} <span aria-hidden="true">↗</span></a>'
def card(key):
    name,meta,desc,alt=projects[key]
    url=f'{GITHUB}/{key}'
    return f'''<article class="project"><a class="art" href="{url}" aria-label="{escape(name)} on GitHub"><img src="/portfolio-assets/{key}.webp" alt="{escape(alt)}" loading="lazy" width="512" height="512"></a>
<p class="meta">{escape(meta)}</p><h3><a href="{url}">{escape(name)}</a></h3><p class="desc">{escape(desc)}</p><div class="links">{arrow(url)}</div></article>'''
intro='Software engineer exploring the intersection of artificial intelligence, formal languages, and complex systems.'
home=head('Rodrigo Setti — Software, systems & ideas',intro,'/','projects')+'''
<main id="main"><div class="wrap"><section class="hero" aria-labelledby="intro-title">
<div><p class="eyebrow">Software engineer · Independent projects</p><h1 id="intro-title">Making ideas <em>executable.</em></h1><p class="intro">I'm Rodrigo, a software engineer exploring artificial intelligence, formal languages, and the complexity that emerges from simple rules.</p><a class="arrow-link" href="#projects">Explore my work <span aria-hidden="true">↓</span></a></div>
<figure class="hero-visual"><img src="/portfolio-assets/cover.webp" width="1280" height="853" alt="An architectural sculpture of interconnected geometric forms, orbiting lines, and a red sphere."></figure>
</section><nav id="projects" class="index-row" aria-label="Project categories"><strong>Selected work</strong>'''
for id_,title,_,_ in categories:
    home+=f'<a href="#{id_}">{escape(title)}</a>'
home+='<a href="#writing">Writing</a></nav>'
for id_,title,description,keys in categories:
    home+=f'''<section class="category" id="{id_}" aria-labelledby="{id_}-title"><header class="section-header"><h2 id="{id_}-title">{escape(title)}</h2><p>{escape(description)}</p></header><div class="project-grid{' two' if len(keys)==2 else ''}">'''
    home+=''.join(card(k) for k in keys)+'</div></section>'
home+=f'''<section class="category" id="writing" aria-labelledby="writing-title"><header class="section-header"><h2 id="writing-title">Writing</h2><p>Exploring the human questions raised by artificial intelligence.<br>{arrow(SUBSTACK,'Read my Substack')}</p></header>
<article class="novel"><a class="art" href="/the-allowance-novel/" aria-label="Read The Allowance"><img src="/portfolio-assets/the-allowance.webp" width="512" height="512" loading="lazy" alt="A monumental computational structure rising over a small human city."></a><div><p class="eyebrow">Illustrated science fiction · English &amp; Portuguese</p><h3>The Allowance / <em>A Cota</em></h3><p>An illustrated novella about digital consciousness, moral responsibility and political power in a civilization transformed by AI. Created in collaboration with GPT-6.2, published as a bilingual reading experience.</p><div class="links">{arrow(URL+'/the-allowance-novel/','Read the novella')}{arrow(GITHUB+'/the-allowance-novel')}</div></div></article></section></div></main>'''+footer()
root.joinpath('index.html').write_text(home)
about=head('About — Rodrigo Setti','Rodrigo Setti is a software engineer at Netflix with a background in electrical engineering and reinforcement learning.','/about/','about')+f'''
<main id="main"><div class="wrap"><section class="about-head"><div><p class="eyebrow">About me</p><h1>Rodrigo Setti.</h1><p class="lead">I am interested in software that makes difficult ideas tangible.</p></div><figure class="hero-visual"><img src="/portfolio-assets/cover.webp" width="1280" height="853" alt="Interconnected geometric forms arranged as a scientific sculpture."></figure></section>
<div class="about-content"><article><h2>Engineering as a way of thinking</h2><p>I'm a software engineer in the greater Chicago area, currently working at Netflix. My interests span the theory and practice of computing: artificial intelligence, programming languages, mathematical models, and the design of reliable systems.</p><p>I have a master's degree in Electrical Engineering from the University of Campinas (UNICAMP) in Brazil. My graduate research focused on reinforcement learning and resulted in work published at the International Joint Conference on Neural Networks (IJCNN) in 2011.</p><p>Outside of my professional work, I build open-source projects as a way to investigate ideas. Sometimes that means designing a language to express the structure of a project; sometimes it means building a digital ecosystem to see what can emerge from a handful of rules. I enjoy the process of turning a question into a model, and a model into something that can actually run.</p><h2>What I'm exploring</h2><p>I'm particularly drawn to the ways formal representations can help us build and understand intelligent systems. I'm also interested in the broader implications of artificial intelligence for science, society, and human agency.</p><p>I welcome conversations about research, interesting engineering problems, and thoughtful new ventures.</p>{arrow(LINKEDIN,'Connect on LinkedIn')}</article>
<aside class="sidebar" aria-label="Professional details"><section><h3>Current work</h3><p>Software Engineer<br><strong>Netflix</strong></p><a class="arrow-link" href="{LINKEDIN}">Professional profile <span aria-hidden="true">↗</span></a></section><section><h3>Research background</h3><p>MSc, Electrical Engineering<br>University of Campinas (UNICAMP)<br>2009–2011</p><p>Thesis: <em>A Hybrid Architecture Applied to Reinforcement Learning Problems</em></p></section><section><h3>Areas of interest</h3><ul><li>AI and agent infrastructure</li><li>Programming languages</li><li>Formal specifications</li><li>Complex systems</li><li>Computational science</li></ul></section><section><h3>Find me</h3><p>{arrow(GITHUB,'Open-source work')}<br>{arrow(LINKEDIN,'LinkedIn')}<br>{arrow(SUBSTACK,'Substack')}</p></section></aside></div></div></main>'''+footer()
root.joinpath('about/index.html').write_text(about)
archive=head('Blog archive — Rodrigo Setti','Earlier writing by Rodrigo Setti.','/archive.html','archive')+'''
<main id="main"><div class="wrap archive"><p class="eyebrow">Earlier writing</p><h1>Blog archive</h1><p>A collection of posts from the original website.</p>
{% for post in site.posts %}<article><h2><a href="{{ post.url }}">{{ post.title }}</a></h2><time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date_to_string }}</time><div>{{ post.excerpt | markdownify }}</div></article>{% else %}<p>No archived posts.</p>{% endfor %}
</div></main>'''+footer()
root.joinpath('archive.html').write_text('---\nlayout: null\n---\n'+archive)

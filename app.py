from pathlib import Path
import base64
import streamlit as st

# ------------------------------------------------------------
# Ramani's Agent's Studio | Streamlit landing page
# Edit the content and contact details in this file as needed.
# ------------------------------------------------------------
BASE_DIR = Path(__file__).parent
ASSET_DIR = BASE_DIR / "assets"

st.set_page_config(
    page_title="Ramani's Agent's Studio | Agentic AI for Business",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Brand palette: deep navy = trust, teal = clarity/action, electric blue = innovation.
NAVY = "#071B36"
NAVY_2 = "#0B2850"
TEAL = "#08C6C5"
BLUE = "#328BFF"
INK = "#10213D"
MUTED = "#5D6B82"
PALE = "#F3F7FC"
HERO_IMAGE = base64.b64encode((ASSET_DIR / "hero_business.jpg").read_bytes()).decode("ascii")
HERO_BG = f"data:image/jpeg;base64,{HERO_IMAGE}"

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@400;500;600;700;800&display=swap');
:root {{ --navy:{NAVY}; --navy2:{NAVY_2}; --teal:{TEAL}; --blue:{BLUE}; --ink:{INK}; --muted:{MUTED}; }}
html {{ scroll-behavior:smooth; }}
.stApp {{ background:{PALE}; color:var(--ink); font-family:'DM Sans',sans-serif; }}
.block-container {{ padding-top:0.7rem; padding-bottom:0; max-width:1440px; }}
header[data-testid="stHeader"] {{ background:transparent; }}
#MainMenu, footer {{visibility:hidden;}}
[data-testid="stToolbar"] {{right:1rem;}}
section[data-testid="stSidebar"] {{display:none;}}
/* top navigation */
.nav-wrap {{ display:flex; align-items:center; justify-content:space-between; gap:1rem; padding:12px 2px 18px; }}
.brand {{ display:flex; align-items:center; gap:12px; color:var(--navy); font-weight:800; font-size:1.04rem; line-height:1.08; }}
.brand-mark {{ width:42px; height:42px; border-radius:13px; display:grid; place-items:center; color:white; font-size:1.5rem; font-weight:800; background:linear-gradient(145deg,var(--teal),#2866E8); box-shadow:0 8px 22px #0abfc544; }}
.brand small {{ display:block; font-size:.65rem; color:#62718a; font-weight:500; margin-top:4px; }}
.nav-links {{ display:flex; align-items:center; gap:25px; font-size:.88rem; font-weight:700; }}
.nav-links a {{ color:#273b58; text-decoration:none; }}
.nav-links a:hover {{color:#00aeb2;}}
/* hero */
.hero {{ position:relative; overflow:hidden; border-radius:22px; min-height:500px; background:linear-gradient(90deg,rgba(5,22,47,.98) 0%,rgba(5,22,47,.92) 37%,rgba(5,22,47,.32) 69%,rgba(5,22,47,.05) 100%),url('{HERO_BG}') center 38%/cover; display:flex; align-items:center; padding:58px 5.2%; box-shadow:0 20px 48px #0a224022; }}
.hero-copy {{ max-width:610px; color:white; position:relative; z-index:2; }}
.eyebrow {{ display:inline-flex; align-items:center; gap:8px; color:#8ff6ef; border:1px solid #38d9d477; background:#0ccac51b; border-radius:30px; padding:8px 13px; font-size:.78rem; font-weight:800; letter-spacing:.08em; text-transform:uppercase; }}
.hero h1 {{ color:white; font-family:Manrope,sans-serif; font-size:clamp(2.7rem,5vw,4.7rem); line-height:1.02; letter-spacing:-.055em; margin:23px 0 14px; font-weight:800; }}
.gradient-text {{ background:linear-gradient(90deg,#10e0d2,#42a8ff); -webkit-background-clip:text; background-clip:text; color:transparent; }}
.hero h3 {{ color:#f3f8ff; font-size:1.35rem; margin:0 0 14px; font-weight:700; }}
.hero p {{ color:#d7e5f5; font-size:1.02rem; line-height:1.65; max-width:540px; margin-bottom:25px; }}
.hero-actions {{ display:flex; gap:12px; flex-wrap:wrap; }}
.pill-note {{ margin-top:25px; color:#b9cde3; font-size:.82rem; }}
/* streamlit buttons */
.stLinkButton a, .stButton button {{ border-radius:999px!important; font-weight:800!important; padding:.62rem 1.25rem!important; border:0!important; }}
.stLinkButton a {{ background:linear-gradient(90deg,#09c8c5,#168fda)!important; color:#06223e!important; }}
.stButton button[kind="primary"] {{ background:linear-gradient(90deg,#09c8c5,#168fda)!important; color:#06223e!important; }}
.stButton button[kind="secondary"] {{ background:transparent!important; color:white!important; border:1px solid #c8d8ed!important; }}
/* benefits */
.benefit-row {{ display:grid; grid-template-columns:repeat(5,1fr); gap:0; background:white; border:1px solid #e7edf5; border-radius:17px; box-shadow:0 12px 30px #132b4a0b; margin:20px 0 48px; padding:18px 8px; }}
.benefit {{ display:flex; align-items:center; gap:12px; padding:5px 18px; border-right:1px solid #e6ebf2; }}
.benefit:last-child {{border:0;}} .benefit-icon {{font-size:1.7rem;}} .benefit strong {{display:block;color:var(--ink);font-size:.92rem;}} .benefit span:last-child {{display:block;color:var(--muted);font-size:.76rem;margin-top:3px;}}
/* section headings */
.section-kicker {{ color:#078e98; text-transform:uppercase; letter-spacing:.1em; font-size:.76rem; font-weight:800; margin-bottom:8px; }}
.section-title {{ color:var(--navy); font-family:Manrope,sans-serif; font-size:clamp(1.8rem,3vw,2.55rem); font-weight:800; letter-spacing:-.04em; line-height:1.12; margin:0 0 10px; }}
.section-sub {{ color:var(--muted); line-height:1.65; font-size:1rem; max-width:700px; }}
/* cards */
.industry-card {{ background:white; border:1px solid #e7edf5; border-radius:16px; overflow:hidden; box-shadow:0 12px 28px #122c4b0d; height:100%; transition:transform .2s ease,box-shadow .2s ease; }}
.industry-card:hover {{ transform:translateY(-4px); box-shadow:0 18px 35px #122c4b18; }}
.industry-card img {{width:100%;height:165px;object-fit:cover;display:block;}}
.industry-content {{padding:16px 17px 18px;}}
.industry-content h4 {{color:var(--navy);font-size:1.03rem;margin:0 0 7px;font-weight:800;}}
.industry-content p {{color:var(--muted);font-size:.84rem;line-height:1.55;margin:0;}}
.tag {{display:inline-block;margin-top:12px;padding:5px 9px;border-radius:20px;background:#e8fbfa;color:#087f84;font-size:.7rem;font-weight:800;}}
/* process */
.process-card {{background:white;border:1px solid #e2eaf4;border-radius:17px;padding:23px 16px;text-align:center;min-height:180px;box-shadow:0 9px 25px #132b4a08;}}
.process-num {{width:37px;height:37px;border-radius:50%;margin:0 auto 12px;background:linear-gradient(135deg,var(--teal),var(--blue));color:white;display:grid;place-items:center;font-weight:900;}}
.process-card h4 {{color:var(--navy);margin:0 0 7px;font-weight:800;}}
.process-card p {{color:var(--muted);font-size:.85rem;line-height:1.5;margin:0;}}
/* service panel */
.service-panel {{height:100%;padding:21px;border-radius:16px;background:linear-gradient(145deg,#0a2345,#0b3b66);border:1px solid #1c5d83;color:white;}}
.service-panel h4 {{color:white;margin:0 0 7px;font-size:1.02rem;}}
.service-panel p {{color:#c4d9ee;font-size:.84rem;line-height:1.55;margin:0;}}
.service-symbol {{font-size:1.65rem;margin-bottom:13px;}}
/* CTA / footer */
.cta-band {{background:linear-gradient(110deg,#071b36,#0b3970 72%,#075c86);border-radius:20px;padding:34px 38px;color:white;}}
.cta-band h2 {{color:white;font-family:Manrope,sans-serif;font-size:clamp(1.6rem,3vw,2.25rem);font-weight:800;margin:0 0 8px;}}
.cta-band p {{color:#d1e2f2;margin:0;line-height:1.6;}}
.footer {{padding:28px 5px 18px;color:#6a7890;font-size:.78rem;}}
hr {{border-color:#e1e9f2!important;margin:42px 0!important;}}
/* form */
[data-testid="stForm"] {{background:white;padding:22px;border:1px solid #e5edf5;border-radius:16px;}}
label {{font-weight:700!important;color:#243955!important;}}
@media(max-width:900px) {{ .nav-links {{gap:12px;font-size:.76rem;}} .hero {{min-height:480px;background-position:58% center;}} .benefit-row {{grid-template-columns:repeat(2,1fr);}} .benefit:nth-child(2n) {{border-right:0;}} }}
@media(max-width:650px) {{ .nav-wrap {{align-items:flex-start;flex-direction:column;}} .nav-links {{flex-wrap:wrap;gap:12px;}} .hero {{padding:36px 25px;min-height:560px;background:linear-gradient(90deg,rgba(5,22,47,.96),rgba(5,22,47,.78)),url('{HERO_BG}') center/cover;}} .hero h1 {{font-size:2.8rem;}} .benefit-row {{grid-template-columns:1fr;}} .benefit {{border-right:0;border-bottom:1px solid #e6ebf2;padding:12px 18px;}} .benefit:last-child {{border-bottom:0;}} .cta-band {{padding:26px 22px;}} }}
</style>
""", unsafe_allow_html=True)

# Header / navigation
st.markdown("""
<div class="nav-wrap" id="top">
  <div class="brand"><div class="brand-mark">R</div><div>Ramani's Agent's Studio<small>Your Ideas • Our AI Agents • Real Business Impact</small></div></div>
  <div class="nav-links">
    <a href="#top">Home</a><a href="#about">About</a><a href="#services">Services</a><a href="#industries">Industries</a><a href="#how">How It Works</a><a href="#faq">FAQs</a>
  </div>
  <a href="#contact" style="text-decoration:none;background:#08c6c5;color:#06213e;padding:10px 17px;border-radius:30px;font-size:.82rem;font-weight:800;white-space:nowrap;">✉ Contact Us</a>
</div>
""", unsafe_allow_html=True)

# Hero
st.markdown("""
<section class="hero">
 <div class="hero-copy">
  <div class="eyebrow">✦ Practical AI for growing businesses</div>
  <h1>Transform Your Business with <span class="gradient-text">Agentic AI</span></h1>
  <h3>Smart AI Agents. Real Business Results.</h3>
  <p>At Ramani's Agent's Studio, we build helpful AI agents that take care of repetitive work, respond to customers, organize information and help your business grow — while you focus on what matters most.</p>
  <div class="hero-actions"><a href="#contact" style="text-decoration:none;background:linear-gradient(90deg,#09d2c8,#159be2);color:#06213e;padding:14px 22px;border-radius:30px;font-weight:800;">✦ Get Started</a><a href="#how" style="text-decoration:none;border:1px solid #d8e7f7;color:white;padding:13px 22px;border-radius:30px;font-weight:700;">▶ See How It Works</a></div>
  <div class="pill-note">✓ Built around your workflow &nbsp; ✓ Human-approved when it matters &nbsp; ✓ Designed to scale</div>
 </div>
</section>
""", unsafe_allow_html=True)

st.markdown("""
<div class="benefit-row">
 <div class="benefit"><span class="benefit-icon">⚡</span><div><strong>Save Time</strong><span>Automate repeat tasks</span></div></div>
 <div class="benefit"><span class="benefit-icon">📈</span><div><strong>Grow Business</strong><span>Respond to more leads</span></div></div>
 <div class="benefit"><span class="benefit-icon">✦</span><div><strong>Improve Efficiency</strong><span>Reduce manual work</span></div></div>
 <div class="benefit"><span class="benefit-icon">🤝</span><div><strong>Better Customer Care</strong><span>Helpful, timely support</span></div></div>
 <div class="benefit"><span class="benefit-icon">🎯</span><div><strong>Stay Ahead</strong><span>Make room to innovate</span></div></div>
</div>
""", unsafe_allow_html=True)

# About / simple language
st.markdown('<div id="about"></div><div class="section-kicker">A smarter way to work</div><div class="section-title">What can an AI agent do for your business?</div><div class="section-sub">Think of an AI agent as a digital team member. You give it a clear job, connect the tools it needs, and set the rules. It can then handle routine steps and bring important decisions back to you.</div>', unsafe_allow_html=True)
st.write("")
a,b,c=st.columns(3)
for col,icon,title,desc in [
    (a,"💬","Talk to customers","Answer common questions, share information and collect enquiries even outside business hours."),
    (b,"🗂️","Handle routine work","Organize requests, summarize documents, prepare follow-ups and move information between tools."),
    (c,"📊","Support better decisions","Turn scattered information into clear summaries, reminders and useful business insights.")]:
    with col:
        st.markdown(f'<div class="service-panel"><div class="service-symbol">{icon}</div><h4>{title}</h4><p>{desc}</p></div>',unsafe_allow_html=True)

st.markdown('<div id="services"></div><hr><div class="section-kicker">What we build</div><div class="section-title">AI solutions made for everyday business needs</div><div class="section-sub">Start with one time-consuming task. We map the process, build a focused solution and improve it with your feedback.</div>',unsafe_allow_html=True)
services=[
    ("🤖","AI Customer Support","A website or WhatsApp-ready assistant concept that answers FAQs, captures leads and routes complex requests to your team."),
    ("⚙️","Workflow Automation","Connect routine steps such as enquiry capture, follow-up reminders, task creation and status updates."),
    ("🧠","Knowledge Assistants","Help your team find answers from approved business documents, policies, product details and internal guides."),
    ("📥","Lead Management","Collect prospect details, qualify enquiries with your criteria and prepare organized hand-offs for sales."),
    ("📄","Document & Report Assistants","Extract key information, draft summaries and prepare repeatable reports for human review."),
    ("🔗","Custom AI Integrations","Plan and build AI-powered workflows around the tools and processes your business already uses.")]
cols=st.columns(3,gap="medium")
for i,(icon,title,desc) in enumerate(services):
    with cols[i%3]:
        st.markdown(f'<div class="industry-card" style="padding:20px;margin-bottom:16px;min-height:190px;"><div style="font-size:1.7rem;margin-bottom:12px;">{icon}</div><h4 style="color:#071b36;margin:0 0 8px;">{title}</h4><p style="color:#5d6b82;font-size:.86rem;line-height:1.6;margin:0;">{desc}</p></div>',unsafe_allow_html=True)

# Industries
st.markdown('<div id="industries"></div><hr><div class="section-kicker">Industry solutions</div><div class="section-title">Practical AI for the way your industry works</div><div class="section-sub">Every business is different. These are examples of how AI agents can support common tasks in different industries.</div>',unsafe_allow_html=True)
industries=[
    ("hotel.jpg","Hotels & Hospitality","Handle guest FAQs, booking enquiries, check-in information and feedback collection.","Guest experience"),
    ("restaurant.jpg","Restaurants & Cafés","Answer menu questions, capture table enquiries, share opening hours and collect feedback.","Guest enquiries"),
    ("jewellery.jpg","Jewellery & Retail","Respond to product questions, organize catalogue enquiries and support post-purchase follow-ups.","Retail support"),
    ("bakery.jpg","Cakes & Bakeries","Collect custom cake requirements, explain options, record order details and send reminders.","Order assistance"),
    ("small_business.jpg","Small Businesses","Capture leads, answer repeat questions, organize tasks and keep customer follow-ups moving.","Business operations"),
]
cols=st.columns(5,gap="small")
for col,(image,title,desc,tag) in zip(cols,industries):
    with col:
        st.markdown('<div class="industry-card">',unsafe_allow_html=True)
        st.image(str(ASSET_DIR/image),use_container_width=True)
        st.markdown(f'<div class="industry-content"><h4>{title}</h4><p>{desc}</p><span class="tag">{tag}</span></div></div>',unsafe_allow_html=True)

# How it works
st.markdown('<div id="how"></div><hr><div class="section-kicker">A clear, collaborative process</div><div class="section-title">From business challenge to helpful AI agent</div><div class="section-sub">No confusing technical language. We work with you at each stage so the solution fits your goals and your team.</div>',unsafe_allow_html=True)
steps=[("01","Discover","We understand your business, the task you want to improve and what a successful result looks like."),("02","Design & Build","We map the workflow, create the agent and test it using realistic business scenarios."),("03","Launch & Improve","We help you review results, refine the workflow and plan the next useful improvement.")]
cols=st.columns(3,gap="medium")
for col,(num,title,desc) in zip(cols,steps):
    with col:
        st.markdown(f'<div class="process-card"><div class="process-num">{num}</div><h4>{title}</h4><p>{desc}</p></div>',unsafe_allow_html=True)

# Trust panel
st.write("")
left,right=st.columns([1.25,1],gap="large")
with left:
    st.markdown('<div class="section-kicker">Built responsibly</div><div class="section-title" style="font-size:1.8rem;">Useful automation, with people in control</div><div class="section-sub">AI should support your team — not leave you guessing. We plan for clear boundaries, human review and careful handling of business information.</div>',unsafe_allow_html=True)
with right:
    st.markdown('''<div style="background:linear-gradient(120deg,#d9fbf7,#e5f1ff);border:1px solid #b9e8e8;border-radius:17px;padding:23px 25px;color:#10213d;">
    <div style="font-size:1.05rem;font-weight:800;margin-bottom:12px;">🛡️ Your business. Your rules.</div>
    <div style="line-height:2.1;font-size:.9rem;"><b style="color:#079b91;">✓</b> Human approval for important actions<br><b style="color:#079b91;">✓</b> Clear scope and access permissions<br><b style="color:#079b91;">✓</b> Transparent workflow documentation<br><b style="color:#079b91;">✓</b> Testing before wider rollout</div></div>''',unsafe_allow_html=True)

# FAQ
st.markdown('<div id="faq"></div><hr><div class="section-kicker">Frequently asked questions</div><div class="section-title">A few things business owners ask</div>',unsafe_allow_html=True)
faqs=[
    ("Do I need technical knowledge to work with you?","No. You explain your business challenge in everyday language. We help translate it into a clear workflow and explain the solution without unnecessary jargon."),
    ("Will AI replace my employees?","The goal is to reduce repetitive work and support your team. Important customer, financial or business decisions should remain with the appropriate people."),
    ("Can you build something for my type of business?","Most likely. We begin by understanding your process and then confirm what is practical, useful and safe to automate."),
    ("How long does a project take?","It depends on the workflow, integrations and testing needed. After an initial discussion, we can suggest a realistic scope and timeline."),
    ("Can I start with a small project?","Yes. A focused pilot around one repetitive task is often a sensible way to evaluate value before expanding.")]
for q,a_text in faqs:
    with st.expander(q): st.write(a_text)

# Contact
st.markdown('<div id="contact"></div><hr>',unsafe_allow_html=True)
st.markdown('''<div class="cta-band"><div class="section-kicker" style="color:#72eee5;">Let's make work simpler</div><h2>Ready to explore what AI can do for your business?</h2><p>Tell us what takes too much time in your business. We’ll help you identify a practical first step.</p></div>''',unsafe_allow_html=True)
st.write("")
contact_left,contact_right=st.columns([1,1.1],gap="large")
with contact_left:
    st.markdown("### Start with a conversation")
    st.write("Share a little about your business and the task you would like to improve. We'll use that as the starting point for a discovery conversation.")
    st.markdown("**Ramani's Agent's Studio**  \nYour Ideas • Our AI Agents • Real Business Impact")
    st.caption("Replace the sample email below with your official business email before publishing.")
    st.link_button("✉ Email the Studio", "mailto:hello@example.com?subject=AI%20Automation%20Enquiry")
with contact_right:
    with st.form("contact_form",clear_on_submit=False):
        st.markdown("#### Tell us about your business")
        name=st.text_input("Your name *",placeholder="Enter your name")
        email=st.text_input("Email address *",placeholder="you@business.com")
        business=st.text_input("Business / industry",placeholder="e.g. Restaurant, Retail, Services")
        need=st.selectbox("What would you like help with?",["Customer support","Workflow automation","Lead management","Document / report assistance","Custom AI solution","Not sure yet"])
        message=st.text_area("What task would you like to make easier?",placeholder="Tell us about a repetitive task or customer process...")
        submitted=st.form_submit_button("Prepare enquiry",type="primary",use_container_width=True)
    if submitted:
        if not name.strip() or not email.strip():
            st.error("Please add your name and email address.")
        elif "@" not in email or "." not in email.split("@")[-1]:
            st.error("Please enter a valid email address.")
        else:
            body=f"Name: {name}\nEmail: {email}\nBusiness: {business}\nInterested in: {need}\n\nMessage:\n{message}"
            import urllib.parse
            mailto="mailto:hello@example.com?subject="+urllib.parse.quote("AI Automation Enquiry")+"&body="+urllib.parse.quote(body)
            st.success("Your enquiry details are ready. Use the button below to open your email app and send them.")
            st.link_button("Open email to send enquiry",mailto)

st.markdown("""<div class="footer"><div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;border-top:1px solid #e0e8f1;padding-top:18px;"><span>© 2026 Ramani's Agent's Studio. All rights reserved.</span><span>Thoughtful automation. Human-led outcomes.</span></div></div>""",unsafe_allow_html=True)

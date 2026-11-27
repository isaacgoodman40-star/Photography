from pathlib import Path
import base64
import streamlit as st

BASE = Path(__file__).parent
IMG = BASE / "assets" / "images"

st.set_page_config(page_title="The Studio | Photography & Stories", layout="wide")

def image_url(name):
    p = IMG / name
    if not p.exists():
        return ""
    ext = p.suffix.lower()
    mime = "image/png" if ext == ".png" else "image/webp" if ext == ".webp" else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()

st.markdown(f"<style>{(BASE/'assets/style.css').read_text()}</style>", unsafe_allow_html=True)

st.markdown("""
<header class="header">
  <div><div class="logo">THE STUDIO</div><div class="tagline">PHOTOGRAPHY &amp; STORIES</div></div>
  <nav><a href="#home">Home</a><a href="#portfolio">Portfolio</a><a href="#services">Services</a><a href="#about">About</a><a href="#shop">Shop</a></nav>
  <a class="outline" href="#booking">BOOK A SESSION ↗</a>
</header>
""", unsafe_allow_html=True)

hero = image_url("hero-wedding.jpg")
hero_bg = f"background-image:linear-gradient(90deg,rgba(10,10,9,.82),rgba(10,10,9,.25)),url('{hero}');" if hero else ""
st.markdown(f"""
<section id="home" class="hero" style="{hero_bg}">
 <div class="eyebrow">WEDDINGS · PORTRAITS · MOMENTS</div>
 <h1>Every moment<br><em>tells a story.</em></h1>
 <p>Timeless photography for the people, places<br class="desktop"> and memories that matter most.</p>
 <a class="button" href="#portfolio">EXPLORE MY WORK ↗</a>
 <a class="button alt" href="#booking">BOOK A SESSION</a>
</section>
<section class="welcome">
 <div class="eyebrow">WELCOME TO THE STUDIO</div>
 <h2>The beauty of <em>being<br>present.</em></h2>
 <p>From once-in-a-lifetime celebrations to the little moments worth remembering, every story deserves to be beautifully captured.</p>
</section>
""", unsafe_allow_html=True)

st.markdown('<section id="portfolio" class="portfolio"><div class="eyebrow">A FEW OF MY FAVOURITE STORIES</div><h2>Explore the portfolio.</h2><div class="tiles">', unsafe_allow_html=True)
for title, file, cls in [
    ("Weddings", "weddings.jpg", "wedding"),
    ("Portraits", "portraits.jpg", "portrait"),
    ("Couples", "couples.jpg", "couples"),
    ("Pets", "pets.jpg", "pets"),
]:
    src = image_url(file)
    style = f"background-image:linear-gradient(0deg,rgba(0,0,0,.58),transparent 65%),url('{src}')" if src else ""
    st.markdown(f'<a class="tile {cls}" href="#booking" style="{style}"><span>{title} ↗</span></a>', unsafe_allow_html=True)
st.markdown('</div></section>', unsafe_allow_html=True)

about = image_url("about.jpg")
about_html = f'<img src="{about}" alt="Photographer at work">' if about else '<div class="placeholder">Add about.jpg to assets/images</div>'
st.markdown(f"""
<section id="about" class="about">
 <div>{about_html}</div>
 <div><div class="eyebrow">BEHIND THE LENS</div><h2>A photographer<br>with a <em>dream.</em></h2>
 <p>Capturing human connections today, with an ambition to explore wildlife photography tomorrow.</p>
 <a class="button alt" href="#booking">READ THE STORY ↗</a></div>
</section>
<section id="services" class="services">
 <div class="eyebrow">THE EXPERIENCE</div><h2>Photography for<br><em>your moments.</em></h2>
 <div class="service-grid">
  <article><small>01</small><h3>Weddings</h3><p>Honest, heartfelt coverage of your day, from the quiet moments to the celebrations.</p></article>
  <article><small>02</small><h3>Portraits</h3><p>Natural portraits that feel like you, in a place that means something.</p></article>
  <article><small>03</small><h3>Couples &amp; pets</h3><p>Little adventures and big connections, captured with care.</p></article>
 </div>
</section>
<section id="shop" class="shop"><div class="eyebrow">THE PRINT SHOP</div><h2>Bring a little beauty<br><em>into your space.</em></h2>
<p>Discover photographs available as fine-art prints and digital downloads.</p><span class="button">SHOP PRINTS ↗</span>
<p class="note">The shop and payment system will be connected in a later stage.</p></section>
<section id="booking" class="booking"><div class="eyebrow">LET'S MAKE SOMETHING MEANINGFUL</div><h2>Your story starts<br><em>here.</em></h2><p>Have a date in mind or a question about a session? Get in touch.</p></section>
""", unsafe_allow_html=True)

with st.form("enquiry"):
    st.subheader("Send a booking enquiry")
    c1, c2 = st.columns(2)
    with c1:
        name = st.text_input("Your name")
        email = st.text_input("Email address")
    with c2:
        service = st.selectbox("Session type", ["Wedding", "Portrait", "Couples", "Pets", "Other"])
        date = st.text_input("Preferred date (optional)")
    message = st.text_area("Tell me a little about what you have in mind")
    sent = st.form_submit_button("SEND ENQUIRY")
    if sent:
        if not name.strip() or not email.strip():
            st.error("Please enter your name and email address.")
        else:
            st.success("Prototype only: this enquiry has not been sent or saved.")

st.markdown('<footer><div class="logo">THE STUDIO</div><div class="tagline">PHOTOGRAPHY &amp; STORIES</div><p>© The Studio · Photography &amp; Stories</p></footer>', unsafe_allow_html=True)
st.caption("Design prototype only. Enquiries are not stored; shop, payments, bookings and admin tools are not live.")\n
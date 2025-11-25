<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Android Club</title>
  <style>
    body {
      margin: 0;
      font-family: Arial, sans-serif;
      background: #0c0c0c;
      color: white;
    }
    header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 20px;
      background: #111;
      position: sticky;
      top: 0;
      z-index: 100;
    }
    header h1 {
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 24px;
    }
    .menu-icon {
      font-size: 28px;
      cursor: pointer;
    }
    section {
      padding: 40px 20px;
      max-width: 800px;
      margin: auto;
      line-height: 1.6;
    }
    h2 {
      color: #ff7f32;
      border-left: 4px solid #ff7f32;
      padding-left: 10px;
    }
    .section-title {
      font-size: 28px;
      margin-bottom: 10px;
    }
    .highlight {
      color: #ff7f32;
      font-weight: bold;
    }
    nav {
      display: none;
      flex-direction: column;
      background: #111;
      padding: 20px;
      position: absolute;
      right: 20px;
      top: 70px;
      border-radius: 8px;
    }
    nav a {
      color: white;
      text-decoration: none;
      padding: 10px 0;
    }
  </style>
</head>
<body>
  <header>
    <h1>🤖 Android Club</h1>
    <span class="menu-icon" onclick="toggleMenu()">☰</span>
    <nav id="menu">
      <a href="#welcome">Welcome</a>
      <a href="#about">About Us</a>
      <a href="#projects">Projects</a>
      <a href="#events">Events</a>
      <a href="#contact">Contact</a>
    </nav>
  </header>

  <section id="welcome">
    <h2 class="section-title">Welcome Section</h2>
    <p>Welcome to the <span class="highlight">Android Club</span>! Your hub for building cool apps, exploring tech, and collaborating with creative minds.</p>
  </section>

  <section id="about">
    <h2 class="section-title">About Us</h2>
    <p>The Android Club focuses on app development, UI/UX design, and open‑source contributions. We help members learn, build, and showcase real projects.</p>
  </section>

  <section id="projects">
    <h2 class="section-title">Projects Showcase</h2>
    <p>Here you can display your finished or ongoing club projects, app screenshots, GitHub links, etc.</p>
  </section>

  <section id="events">
    <h2 class="section-title">Events</h2>
    <p>List your past hackathons, workshops, or upcoming activities here.</p>
  </section>

  <section id="contact">
    <h2 class="section-title">Contact</h2>
    <p>Reach us via email or follow us on social media platforms.</p>
  </section>

  <script>
    function toggleMenu() {
      let menu = document.getElementById('menu');
      menu.style.display = menu.style.display === 'flex' ? 'none' : 'flex';
    }
  </script>
</body>
</html>

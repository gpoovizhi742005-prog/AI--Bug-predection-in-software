
import React from "react";
import "./Home.css";

function Home() {
  return (
    <section className="home">
      <div className="home-content">
        <h3>Hello, I'm</h3>
        <h1>Poovizhi</h1>
        <h2>Frontend React Developer</h2>

        <p>
          I'm a passionate fresher React Developer.
          I enjoy building modern, responsive and
          user-friendly web applications.
        </p>

        <div className="home-buttons">
          <a href="/contact" className="btn">
            Hire Me
          </a>

          <a
            href="/poovizhi-resume.pdf"
            download
            className="btn"
          >
            Download Resume
          </a>
        </div>
      </div>

      <div className="home-image">
        <img
          src="/profile.jpg"
          alt="Poovizhi Profile"
        />
      </div>
    </section>
  );
}

export default Home;

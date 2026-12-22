
import React from "react";
import "./Projects.css";

function Projects() {

  const projects = [
    {
      title: "Student Management",
      description: "Manage student details with Add, Edit, Delete and Search features.",
      tech: "React.js, CSS, JSON Server"
    },
    {
      title: "Employee Management",
      description: "Manage employee information, department and salary.",
      tech: "React.js, JavaScript, CSS"
    },
    {
      title: "Product Management",
      description: "Manage products, categories, prices and quantities.",
      tech: "React.js, JavaScript, CSS"
    },
    {
      title: "AI Bug Prediction",
      description: "Predict software bugs and display bug analysis using a dashboard.",
      tech: "React.js, Python, Flask"
    }
  ];

  return (
    <section className="projects">
      <h1>My Projects</h1>
      <p>Here are some of my development projects.</p>

      <div className="projects-container">
        {projects.map((project, index) => (
          <div className="project-card" key={index}>
            <h2>{project.title}</h2>

            <p>{project.description}</p>

            <h4>{project.tech}</h4>

            <button>View Project</button>
          </div>
        ))}
      </div>
    </section>
  );
}

export default Projects;

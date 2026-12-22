
import React from "react";
import "./Skills.css";

function Skills() {



const skills = [
  { name: "HTML5", level: "90%" },
  { name: "CSS3", level: "85%" },
  { name: "JavaScript", level: "80%" },
  { name: "React.js", level: "80%" },
  { name: "Node.js", level: "70%" },
  { name: "Express.js", level: "60%" },
  { name: "MongoDB", level: "60%" }
];


  return (
    <section className="skills">
      <h1>My Skills</h1>
      <p>Technologies I have learned</p>

      <div className="skills-container">

        {skills.map((skill, index) => (
          <div className="skill-card" key={index}>
            <h3>{skill.name}</h3>

            <div className="progress-bar">
              <div
                className="progress"
                style={{ width: skill.level }}
              ></div>
            </div>

            <span>{skill.level}</span>
          </div>
        ))}

      </div>
    </section>
  );
}

export default Skills;

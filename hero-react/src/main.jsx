import { createRoot } from "react-dom/client";
import Hero from "./Hero.jsx";
import Story from "./Story.jsx";
import "./story.css";
import "./hero.css";

const root = document.getElementById("hero-root");
if (root) createRoot(root).render(<Hero />);
const story = document.getElementById("story-root");
if (story) createRoot(story).render(<Story />);

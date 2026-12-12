import { createRoot } from "react-dom/client";
import Story from "./Story.jsx";
import "./story.css";

const root = document.getElementById("hero-root");
if (root) createRoot(root).render(<Story />);

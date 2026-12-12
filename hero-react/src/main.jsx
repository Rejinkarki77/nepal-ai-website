import { createRoot } from "react-dom/client";
import Hero from "./Hero.jsx";
import "./hero.css";

const root = document.getElementById("hero-root");
if (root) createRoot(root).render(<Hero />);

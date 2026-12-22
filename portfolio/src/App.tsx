import {
  Navbar,
  Hero,
  About,
  TechStack,
  Projects,
  Experience,
  Certificates,
  Contact,
  Footer,
} from "./components";
import { useReveal } from "./hooks/useReveal";

function App() {
  useReveal();

  return (
    <div id="top" className="relative min-h-screen bg-void text-bone overflow-x-clip">
      <div className="ambient-light" aria-hidden />
      <a
        href="#about"
        className="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[60] focus:rounded-full focus:bg-magenta focus:px-4 focus:py-2 focus:text-void"
      >
        Skip to content
      </a>
      <Navbar />
      <main>
        <Hero />
        <About />
        <Projects />
        <Certificates />
        <Experience />
        <TechStack />
        <Contact />
      </main>
      <Footer />
    </div>
  );
}

export default App;

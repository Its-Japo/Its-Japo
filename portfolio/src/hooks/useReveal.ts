import { useEffect } from "react";

/**
 * Reveals every [data-reveal] element once, the first time it nears the viewport.
 * Content is only hidden after this runs (html.reveal-ready), so without JS or
 * with reduced motion everything is simply visible.
 */
export function useReveal() {
  useEffect(() => {
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    if (!("IntersectionObserver" in window)) return;

    const root = document.documentElement;
    const els = document.querySelectorAll<HTMLElement>("[data-reveal]");

    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          entry.target.classList.add("is-revealed");
          observer.unobserve(entry.target);
        }
      },
      // Fire slightly before the element is fully in view so nothing sits empty
      { rootMargin: "0px 0px -8% 0px", threshold: 0 }
    );

    root.classList.add("reveal-ready");
    els.forEach((el) => observer.observe(el));

    return () => {
      observer.disconnect();
      root.classList.remove("reveal-ready");
    };
  }, []);
}

/** Inline style for the reveal order within a group (0, 1, 2…). */
export const revealOrder = (n: number) => ({ "--d": n }) as React.CSSProperties;

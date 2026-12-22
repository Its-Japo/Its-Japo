import { useId } from "react";
import { usePrefersReducedMotion } from "../hooks/usePrefersReducedMotion";
import { personalInfo } from "../data/portfolioData";

// Same blob as the hero portrait, so the mark and the photo read as one family
const SHAPE_A =
  "M90 170 C220 140 420 150 520 185 C575 205 590 260 585 340 C580 460 595 580 570 650 C550 705 490 715 400 712 C280 708 170 718 80 700 C30 690 15 640 18 560 C22 440 10 320 25 245 C35 195 55 175 90 170 Z";
const SHAPE_B =
  "M110 160 C240 178 400 132 510 165 C572 184 594 242 580 330 C566 452 590 572 575 640 C562 702 500 720 410 704 C300 688 178 724 95 708 C40 698 10 650 22 568 C34 448 18 332 30 250 C40 190 70 156 110 160 Z";

// "J" from Bricolage Grotesque Display Condensed, converted to an outline
const J_GLYPH =
  "M247.4 614.5 244.4 542.6Q248.4 543.6 251.8 544.1Q255.3 544.6 258.7 544.6Q268.1 544.6 274.5 539.1Q280.9 533.7 284.3 521.7Q287.8 509.6 287.8 490.4V285H365.6V492.4Q365.6 534.2 355 561.3Q344.4 588.4 321.5 601.7Q298.6 615 261.2 615Q257.7 615 254.5 615Q251.3 615 247.4 614.5Z";

/**
 * Logo: a small lit blob with a J, beside the name set tight and condensed.
 * The blob breathes slowly; on hover it tilts and the orange outline echo
 * from the portrait slides out from behind it.
 */
export function BrandMark() {
  const reduced = usePrefersReducedMotion();
  const id = useId().replace(/:/g, "");

  return (
    <a href="#top" className="group flex items-center gap-2.5" aria-label={`${personalInfo.name}, back to top`}>
      <svg
        viewBox="-20 120 640 640"
        className="size-10 shrink-0 overflow-visible"
        aria-hidden
      >
        <defs>
          <linearGradient id={`${id}-g`} x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#ff2d95" />
            <stop offset="1" stopColor="#ff7a1a" />
          </linearGradient>
        </defs>
        <g className="origin-center transition-transform duration-500 ease-[var(--ease-out-expo)] [transform-box:fill-box] group-hover:-rotate-[10deg] group-hover:scale-105">
          <path
            d={SHAPE_B}
            fill="none"
            stroke="#ff7a1a"
            strokeWidth="24"
            className="opacity-0 transition-[opacity,transform] duration-500 ease-[var(--ease-out-expo)] group-hover:opacity-100 group-hover:translate-x-[-40px] group-hover:translate-y-[44px]"
          />
          <path d={SHAPE_A} fill={`url(#${id}-g)`}>
            {!reduced && (
              <animate
                attributeName="d"
                dur="9s"
                repeatCount="indefinite"
                values={`${SHAPE_A};${SHAPE_B};${SHAPE_A}`}
                calcMode="spline"
                keyTimes="0;0.5;1"
                keySplines="0.45 0 0.55 1;0.45 0 0.55 1"
              />
            )}
          </path>
          <path d={J_GLYPH} fill="#000" />
        </g>
      </svg>
      <span
        className="flex flex-col uppercase leading-[0.82] text-bone transition-colors group-hover:text-magenta"
        style={{ fontVariationSettings: '"wdth" 75, "opsz" 96', fontWeight: 800, letterSpacing: "0.01em" }}
      >
        <span className="text-[1.05rem]">{personalInfo.firstName}</span>
        <span className="text-[1.05rem]">{personalInfo.lastName}</span>
      </span>
    </a>
  );
}

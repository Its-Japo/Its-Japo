import { useId } from "react";
import { usePrefersReducedMotion } from "../hooks/usePrefersReducedMotion";

// Two versions of the same irregular rounded rectangle. Both use the exact
// same command sequence so SVG can interpolate between them smoothly.
const SHAPE_A =
  "M90 170 C220 140 420 150 520 185 C575 205 590 260 585 340 C580 460 595 580 570 650 C550 705 490 715 400 712 C280 708 170 718 80 700 C30 690 15 640 18 560 C22 440 10 320 25 245 C35 195 55 175 90 170 Z";
const SHAPE_B =
  "M110 160 C240 178 400 132 510 165 C572 184 594 242 580 330 C566 452 590 572 575 640 C562 702 500 720 410 704 C300 688 178 724 95 708 C40 698 10 650 22 568 C34 448 18 332 30 250 C40 190 70 156 110 160 Z";
const MORPH = `${SHAPE_A};${SHAPE_B};${SHAPE_A}`;

function Morph({ duration }: { duration: string }) {
  return (
    <animate
      attributeName="d"
      dur={duration}
      repeatCount="indefinite"
      values={MORPH}
      calcMode="spline"
      keyTimes="0;0.5;1"
      keySplines="0.45 0 0.55 1;0.45 0 0.55 1"
    />
  );
}

export function PortraitBlob({ src, alt }: { src: string; alt: string }) {
  const reduced = usePrefersReducedMotion();
  const id = useId().replace(/:/g, "");

  return (
    <div className="relative w-full">
      {/* Light pooled behind the blob */}
      <div
        aria-hidden
        className="absolute -inset-[12%] -z-10"
        style={{
          background:
            "radial-gradient(45% 38% at 35% 42%, rgb(255 45 149 / 0.45), transparent 70%), radial-gradient(40% 30% at 70% 68%, rgb(255 122 26 / 0.35), transparent 70%)",
        }}
      />
      <svg
        viewBox="0 0 600 720"
        className="block w-full h-auto overflow-visible"
        role="img"
        aria-label={alt}
      >
        <defs>
          <radialGradient id={`${id}-magenta`} cx="30%" cy="22%" r="75%">
            <stop offset="0%" stopColor="#ff2d95" stopOpacity="1" />
            <stop offset="55%" stopColor="#ff2d95" stopOpacity="0.35" />
            <stop offset="100%" stopColor="#ff2d95" stopOpacity="0" />
          </radialGradient>
          <radialGradient id={`${id}-ember`} cx="82%" cy="92%" r="70%">
            <stop offset="0%" stopColor="#ff7a1a" stopOpacity="1" />
            <stop offset="60%" stopColor="#ff7a1a" stopOpacity="0.25" />
            <stop offset="100%" stopColor="#ff7a1a" stopOpacity="0" />
          </radialGradient>
          {/* Photo shows inside the blob, plus everything above its top edge,
              so the head breaks out of the shape */}
          <clipPath id={`${id}-clip`}>
            <path d={SHAPE_A}>{!reduced && <Morph duration="14s" />}</path>
            <rect x="0" y="-40" width="600" height="290" />
          </clipPath>
        </defs>

        {/* Offset outline, a quiet echo of the shape */}
        <path
          d={SHAPE_B}
          transform="translate(-18 22)"
          fill="none"
          stroke="#ff7a1a"
          strokeWidth="2"
          strokeOpacity="0.7"
        >
          {!reduced && <Morph duration="17s" />}
        </path>

        {/* The lit blob */}
        <g>
          <path d={SHAPE_A} fill="#1f1119">
            {!reduced && <Morph duration="14s" />}
          </path>
          <path d={SHAPE_A} fill={`url(#${id}-magenta)`}>
            {!reduced && <Morph duration="14s" />}
          </path>
          <path d={SHAPE_A} fill={`url(#${id}-ember)`}>
            {!reduced && <Morph duration="14s" />}
          </path>
        </g>

        <image
          href={src}
          x="0"
          y="16"
          width="600"
          height="704"
          preserveAspectRatio="xMidYMax meet"
          clipPath={`url(#${id}-clip)`}
        />
      </svg>
    </div>
  );
}

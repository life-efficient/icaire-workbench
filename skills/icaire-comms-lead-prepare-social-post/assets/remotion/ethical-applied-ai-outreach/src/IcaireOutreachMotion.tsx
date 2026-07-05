import React from "react";
import {
  AbsoluteFill,
  Easing,
  Img,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

export type IcaireOutreachClip = {
  accent: string;
  accent2: string;
  kicker: string;
  qr: string;
  steps: string[];
  title: string;
};

const clips = {
  practicalSkills: {
    accent: "#00857a",
    accent2: "#57c7b4",
    kicker: "Responsible decisions in real work",
    qr: "icaire-outreach/ethical-applied-ai-practical-skills-qr.png",
    steps: ["Understand the tool", "Apply it to real tasks", "Check outputs before use"],
    title: "Practical AI skills",
  },
  realWork: {
    accent: "#0b6f88",
    accent2: "#7bc6df",
    kicker: "Useful practice, not abstract theory",
    qr: "icaire-outreach/ethical-applied-ai-real-work-qr.png",
    steps: ["Start with a workflow", "Spot risks and assumptions", "Improve the decision loop"],
    title: "Bring AI into real work",
  },
  framework: {
    accent: "#14584f",
    accent2: "#a6d7ce",
    kicker: "Ethics, governance, and judgment",
    qr: "icaire-outreach/ethical-applied-ai-framework-qr.png",
    steps: ["Define the use case", "Map the people affected", "Choose controls before launch"],
    title: "A framework for AI use",
  },
  register: {
    accent: "#004a44",
    accent2: "#d6a85a",
    kicker: "Ethical Applied AI at ICAIRE",
    qr: "icaire-outreach/ethical-applied-ai-register-qr.png",
    steps: ["Scan the code", "Join the cohort", "Build capability responsibly"],
    title: "Register for the July cohort",
  },
} satisfies Record<string, IcaireOutreachClip>;

export type IcaireOutreachClipId = keyof typeof clips;

const easeOut = Easing.bezier(0.16, 1, 0.3, 1);
const easeInOut = Easing.bezier(0.45, 0, 0.55, 1);
const pop = Easing.bezier(0.34, 1.56, 0.64, 1);
const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };

const rgba = (hex: string, alpha: number) => {
  const value = hex.replace("#", "");
  const r = parseInt(value.slice(0, 2), 16);
  const g = parseInt(value.slice(2, 4), 16);
  const b = parseInt(value.slice(4, 6), 16);
  return `rgba(${r}, ${g}, ${b}, ${alpha})`;
};

const seconds = (value: number, fps: number) => value * fps;

const Background: React.FC<{ accent: string; accent2: string }> = ({ accent, accent2 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const drift = Math.sin((frame / fps) * Math.PI * 0.55) * 22;
  const orb = interpolate(frame, [0, seconds(8, fps)], [0, 1], { ...clamp, easing: easeInOut });

  return (
    <AbsoluteFill
      style={{
        background: "linear-gradient(150deg, #f7fbf9 0%, #edf6f2 54%, #fbf5e9 100%)",
        overflow: "hidden",
      }}
    >
      {Array.from({ length: 18 }).map((_, index) => (
        <div
          key={index}
          style={{
            position: "absolute",
            left: -120,
            top: index * 116 - 240 + drift,
            width: 1400,
            height: 2,
            background: index % 2 ? rgba(accent, 0.13) : "rgba(255,255,255,0.8)",
            transform: "rotate(-5.2deg)",
          }}
        />
      ))}
      <div
        style={{
          position: "absolute",
          right: -220 + orb * 28,
          top: -210 + orb * 18,
          width: 840,
          height: 840,
          borderRadius: "50%",
          background: `radial-gradient(circle, ${rgba(accent2, 0.38)} 0%, ${rgba(accent, 0.12)} 45%, rgba(255,255,255,0) 70%)`,
        }}
      />
      <div
        style={{
          position: "absolute",
          left: 88,
          top: 86,
          width: 904,
          height: 1100,
          border: `1px solid ${rgba(accent, 0.1)}`,
          borderRadius: 48,
          boxShadow: `0 28px 90px ${rgba(accent, 0.08)}`,
        }}
      />
    </AbsoluteFill>
  );
};

const StepCard: React.FC<{ accent: string; index: number; label: string }> = ({ accent, index, label }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const start = seconds(1.05 + index * 0.92, fps);
  const enter = interpolate(frame, [start, start + seconds(0.65, fps)], [0, 1], { ...clamp, easing: easeOut });
  const settle = interpolate(frame, [start + 4, start + seconds(0.58, fps)], [0, 1], { ...clamp, easing: pop });
  const shimmer = interpolate(frame, [start + seconds(0.36, fps), start + seconds(1.22, fps)], [0, 1], {
    ...clamp,
    easing: easeInOut,
  });
  const width = 792 - index * 22;

  return (
    <div
      style={{
        position: "absolute",
        left: 126 + index * 38 + (1 - enter) * 148,
        top: 410 + index * 150 - settle * 16,
        width,
        height: 118,
        opacity: enter,
        transform: `scale(${0.965 + settle * 0.035})`,
        transformOrigin: "center",
        borderRadius: 28,
        background: "rgba(255,255,255,0.94)",
        border: `2px solid ${rgba(accent, 0.2 + settle * 0.24)}`,
        boxShadow: `0 ${18 + settle * 10}px ${32 + settle * 18}px ${rgba(accent, 0.13 + settle * 0.09)}`,
        overflow: "hidden",
      }}
    >
      <div
        style={{
          position: "absolute",
          left: 34,
          top: 31,
          width: 56,
          height: 56,
          borderRadius: 18,
          background: accent,
          color: "white",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          fontSize: 25,
          fontWeight: 850,
        }}
      >
        {String(index + 1).padStart(2, "0")}
      </div>
      <div
        style={{
          position: "absolute",
          left: 118,
          top: 30,
          width: width - 170,
          color: "#15312d",
          fontSize: 42,
          fontWeight: 850,
          lineHeight: 1.02,
          letterSpacing: 0,
        }}
      >
        {label}
      </div>
      <div
        style={{
          position: "absolute",
          left: 28 + shimmer * (width - 124),
          top: 12,
          width: 92,
          height: 94,
          borderRadius: 24,
          background: "rgba(255,255,255,0.34)",
          opacity: Math.sin(shimmer * Math.PI) * 0.7,
          transform: "skewX(-13deg)",
        }}
      />
    </div>
  );
};

const Connector: React.FC<{ accent: string }> = ({ accent }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const progress = interpolate(frame, [seconds(1.35, fps), seconds(4.8, fps)], [0, 1], { ...clamp, easing: easeInOut });
  const dotX = 210 + Math.sin(progress * Math.PI) * 78;
  const dotY = 382 + progress * 470;

  return (
    <svg viewBox="0 0 1080 1350" style={{ position: "absolute", inset: 0, overflow: "visible" }}>
      <path
        d="M210 382 L210 472 L250 590 L250 732 L290 852"
        fill="none"
        stroke={rgba(accent, 0.58)}
        strokeDasharray={`${900 * progress} 900`}
        strokeLinecap="round"
        strokeLinejoin="round"
        strokeWidth={10}
      />
      <circle cx={dotX} cy={dotY} fill={accent} r={12} />
    </svg>
  );
};

const Cta: React.FC<{ accent: string; accent2: string; qr: string }> = ({ accent, accent2, qr }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = interpolate(frame, [seconds(5.1, fps), seconds(5.92, fps)], [0, 1], { ...clamp, easing: easeOut });
  const pulse = 0.5 + Math.sin((frame / fps) * Math.PI * 2.1) * 0.5;

  return (
    <div
      style={{
        position: "absolute",
        left: 102 + (1 - enter) * 46,
        top: 1036,
        width: 876,
        height: 182,
        opacity: enter,
        borderRadius: 34,
        background: "rgba(255,255,255,0.97)",
        border: `2px solid ${rgba(accent, 0.18)}`,
        boxShadow: `0 24px 58px ${rgba(accent, 0.18)}`,
      }}
    >
      <div style={{ position: "absolute", left: 24, top: 24, width: 492, height: 134, borderRadius: 24, background: rgba(accent, 0.08 + pulse * 0.04) }} />
      <div style={{ position: "absolute", left: 56, top: 47, color: accent, fontSize: 38, fontWeight: 900, letterSpacing: 0 }}>
        Register for the July cohort
      </div>
      <div style={{ position: "absolute", left: 56, top: 102, color: "#5b6966", fontSize: 25, fontWeight: 750, letterSpacing: 0 }}>
        Scan the code to join
      </div>
      <div
        style={{
          position: "absolute",
          right: 46,
          top: 18,
          width: 164,
          height: 164,
          borderRadius: 24,
          background: "#f6fbf9",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          transform: `scale(${1 + pulse * 0.024})`,
          boxShadow: `0 0 0 ${3 + pulse * 3}px ${rgba(accent2, 0.2)}`,
        }}
      >
        <Img src={staticFile(qr)} style={{ width: 142, height: 142 }} />
      </div>
    </div>
  );
};

export const IcaireOutreachMotion: React.FC<{ clipId: IcaireOutreachClipId }> = ({ clipId }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const clip = clips[clipId];
  const titleEnter = interpolate(frame, [seconds(0.28, fps), seconds(1.0, fps)], [0, 1], { ...clamp, easing: easeOut });
  const sweep = interpolate(frame, [seconds(4.68, fps), seconds(5.78, fps)], [0, 1], { ...clamp, easing: easeInOut });

  return (
    <AbsoluteFill style={{ fontFamily: "Arial, Helvetica, sans-serif", letterSpacing: 0 }}>
      <Background accent={clip.accent} accent2={clip.accent2} />
      <div style={{ position: "absolute", left: 92, top: 122 + (1 - titleEnter) * 38, width: 142 + titleEnter * 64, height: 10, borderRadius: 99, background: clip.accent, opacity: titleEnter }} />
      <div style={{ position: "absolute", left: 92, top: 196 + (1 - titleEnter) * 38, width: 810, color: "#15312d", fontSize: 72, fontWeight: 950, lineHeight: 1.03, opacity: titleEnter }}>
        {clip.title}
      </div>
      <div style={{ position: "absolute", left: 92, top: 360 + (1 - titleEnter) * 38, width: 760, color: "#5b6966", fontSize: 31, fontWeight: 760, lineHeight: 1.15, opacity: titleEnter }}>
        {clip.kicker}
      </div>
      <Connector accent={clip.accent} />
      {clip.steps.map((step, index) => <StepCard accent={clip.accent} index={index} key={step} label={step} />)}
      <svg style={{ position: "absolute", inset: 0 }} viewBox="0 0 1080 1350">
        <path d={`M150 940 C 360 ${960 - 46 * sweep}, 636 ${948 - 64 * sweep}, ${150 + 744 * sweep} ${940 - 24 * sweep}`} fill="none" stroke={rgba(clip.accent2, 0.8 * sweep)} strokeLinecap="round" strokeWidth={7} />
      </svg>
      <Cta accent={clip.accent} accent2={clip.accent2} qr={clip.qr} />
      <div style={{ position: "absolute", right: 88, bottom: 68, color: "#004a44", fontSize: 25, fontWeight: 850, opacity: 0.82 }}>ICAIRE</div>
    </AbsoluteFill>
  );
};

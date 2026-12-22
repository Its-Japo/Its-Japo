// ============================================
// PORTFOLIO DATA CONFIGURATION
// Edit this file to customize your portfolio
// ============================================

// Profile picture
import itsJapo from "../assets/me-cutout.webp";
// Certificate thumbnails (first page of each PDF, rendered to WebP)
import certReactMid from "../assets/certificates/ReactMid.webp";
import certReactJr from "../assets/certificates/ReactJr.webp";
import certAws from "../assets/certificates/AWSCloudArchitect.webp";
import certPm from "../assets/certificates/ProjectManagement.webp";
import certMean from "../assets/certificates/MEANStackDeveloper.webp";
// Project images - Document Manager
import gdLoginImg from "../assets/projects/gdLogin.webp";
import gdFileTreeImg from "../assets/projects/gdFileTree.webp";
import gdFileViewerImg from "../assets/projects/gdFileViewer.webp";
import gdSearchCriteriaImg from "../assets/projects/gdSearchCriteria.webp";
import gdSearchResultImg from "../assets/projects/gdSearchResult.webp";
// Project images - BioMark
import mcMarkImg from "../assets/projects/mcMark.webp";
import mcRegisterImg from "../assets/projects/mcRegister.webp";
// Project images - AI Business Classifier
import rsAiAgentImg from "../assets/projects/rsAiAgent.webp";
// Project images - Current Budget Manager
import cbm0 from "../assets/projects/cbm_00.webp";
import cbm1 from "../assets/projects/cbm_01.webp";
import cbm2 from "../assets/projects/cbm_02.webp";
import cbm3 from "../assets/projects/cbm_03.webp";
import cbm4 from "../assets/projects/cbm_04.webp";
import cbm5 from "../assets/projects/cbm_05.webp";
import cbm6 from "../assets/projects/cbm_06.webp";
// Project images - Helpdesk
import hd1 from "../assets/projects/hd_01.webp";
import hd2 from "../assets/projects/hd_02.webp";
import hd3 from "../assets/projects/hd_03.webp";
// Project images - nyCloud
import ny1 from "../assets/projects/ny_01.webp";
import ny2 from "../assets/projects/ny_02.webp";
import ny3 from "../assets/projects/ny_03.webp";
// Project images - Logiaduanas
import lg1 from "../assets/projects/lg_00.webp";
import lg2 from "../assets/projects/lg_01.webp";

// Work logos
import paggoLogo from "../assets/work_logos/paggo.webp";
import calzadoRoyLogo from "../assets/work_logos/Logo-Calzado-Roy-Blanco.webp";
import logiaduanasLogo from "../assets/work_logos/logiaduanas.svg";
import alfoilLogo from "../assets/work_logos/alfoil.webp";
import evolucionaLogo from "../assets/work_logos/evoluciona.webp";



export const personalInfo = {
  name: "Joaquin Puente",
  firstName: "Joaquin",
  lastName: "Puente",
  profession: "Full Stack Software Engineer",
  title: "Computer Scientist & Mathematician",
  intro:
    "I build web products end to end, from the database schema to the button you click. Lately that means AI agents that take the tedious parts of a job off people's plates.",
  tagline: "Powered by coffee, which honestly should be a currency.",
  email: "joaquin.puenteg@outlook.com",
  location: "Guatemala City, Guatemala",
  timezone: "UTC-6",
  avatar: itsJapo,
  resumeUrl: "/resume/JoaquinPuente_Resume.pdf", // Served from public/resume/
  resumeUrlEs: "/resume/JoaquinPuente_CV_ES.pdf",
  social: {
    linkedin: "https://www.linkedin.com/in/joaquin-puente/",
    github: "https://github.com/Its-Japo",
  },
};

export const aboutMe = {
  paragraphs: [
    "Hi, I'm Joaquin. I'm a software engineer at Paggo, where I spend most of my days building AI agents and internal tools so the back office can stop doing by hand what a computer should be doing.",
    "I studied computer science and math, so I tend to get curious about why something works, not only whether it does. That curiosity keeps pulling me toward cloud architecture, LLMs, security, and lately, autonomous agents.",
    "I'm open to freelance work, collaborations, mentoring, and new challenges. If you have something in mind, or just want to trade notes over coffee, write me.",
  ],
  highlights: [
    "Full Stack Development",
    "Cloud Architecture",
    "AI & Machine Learning",
    "Secure System Design",
  ],
};

export const techStack = {
  frontend: {
    title: "Frontend Development",
    skills: [
      { name: "HTML5", icon: "html" },
      { name: "CSS3", icon: "css" },
      { name: "Tailwind CSS", icon: "tailwind" },
      { name: "JavaScript", icon: "js" },
      { name: "TypeScript", icon: "ts" },
      { name: "React", icon: "react" },
      { name: "Next.js", icon: "nextjs" },
      { name: "Angular", icon: "angular" },
      { name: "Vue.js", icon: "vue" },
      { name: "Figma", icon: "figma" },
    ],
  },
  backend: {
    title: "Backend Development",
    skills: [
      { name: "Node.js", icon: "nodejs" },
      { name: "Express.js", icon: "express" },
      { name: "Python", icon: "python" },
      { name: "FastAPI", icon: "fastapi" },
      { name: "Java", icon: "java" },
      { name: "Spring Boot", icon: "spring" },
      { name: "Rust", icon: "rust" },
      { name: "Go", icon: "go" },
      { name: "GraphQL", icon: "graphql" },
    ],
  },
  database: {
    title: "Databases",
    skills: [
      { name: "PostgreSQL", icon: "postgres" },
      { name: "MySQL", icon: "mysql" },
      { name: "MongoDB", icon: "mongodb" },
      { name: "Redis", icon: "redis" },
      { name: "SQLite", icon: "sqlite" },
      { name: "DynamoDB", icon: "dynamodb" },
    ],
  },
  cloud: {
    title: "Cloud & Infrastructure",
    skills: [
      { name: "AWS", icon: "aws" },
      { name: "Google Cloud", icon: "gcp" },
      { name: "Docker", icon: "docker" },
      { name: "Kubernetes", icon: "kubernetes" },
      { name: "Terraform", icon: "terraform" },
    ],
  },
  tools: {
    title: "Development Tools",
    skills: [
      { name: "Git", icon: "git" },
      { name: "GitHub", icon: "github" },
      { name: "Bitbucket", icon: "bitbucket" },
      { name: "Neovim", icon: "neovim" },
      { name: "Linux", icon: "linux"}
    ],
  },
};

export interface Project {
  id: string;
  title: string;
  description: string;
  longDescription: string;
  technologies: string[];
  image: string; // Path to project screenshot
  images?: string[]; // Additional screenshots for detail view
  liveUrl?: string;
  githubUrl?: string;
  featured: boolean;
  greatestChallenge?: string; // Optional field for describing the biggest challenge faced
}

export const projects: Project[] = [
  {
    id: "logiaduanas",
    title: "Logiaduanas operations system",
    description: "The system a customs agency runs its whole day on",
    longDescription: `Logiaduanas SA runs its core operations on this system. The team manages every process in one place, generates the Excel files they used to build by hand, chats with their clients, and automates the repetitive steps of their workflow.`,
    technologies: ["Bun", "MySQL", "NodeJs", "AWS", "Typescript"],
    image: lg1,
    images: [lg2],
    liveUrl: "logiaduanas.inksightdev.com",
    githubUrl: "",
    featured: true,
  },
  {
    id: "aiBusinessClassifier",
    title: "AI Business Classifier",
    description: "An AI agent that vets new businesses before they get service",
    longDescription: `The risk and monitoring team used to review every business by hand before approving it. I built an autonomous agent that looks at the submitted images and the business's presence online, then recommends whether to approve or deny service, so the team only steps in on the hard calls.`,
    technologies: ["Python", "MySQL", "OpenAI", "Google Cloud"],
    image: rsAiAgentImg,
    images: [],
    liveUrl: "",
    githubUrl: "",
    featured: true,
  },
  {
    id: "documentManager",
    title: "Document Manager",
    description: "Find any document with search fields you define yourself",
    longDescription: `A full stack document manager built around search. Users collect documents into a file tree, define their own search fields with dynamic data types, and tune the indexes behind them. Admins get a role-based permission system where every permission is configurable.`,
    technologies: ["PostgreSQL", "Rust", "Angular", "AWS"],
    image: gdLoginImg,
    images: [gdSearchCriteriaImg, gdSearchResultImg, gdFileTreeImg, gdFileViewerImg],
    liveUrl: "",
    githubUrl: "",
    featured: true,
  },
  {
    id: "currentBM",
    title: "Current, budget manager",
    description: "Track expenses across accounts and currencies",
    longDescription: `A budgeting app for people who like to know exactly where their money goes. You can set up several accounts, convert between currencies, set budget limits with email alerts, and follow your spending by category on a dashboard.`,
    technologies: ["Next.js", "Vue.js", "AWS", "DynamoDB"],
    image: cbm0,
    images: [cbm1, cbm2, cbm3, cbm4, cbm5, cbm6],
    liveUrl: "",
    githubUrl: "",
    featured: true,
  },
  {
    id: "helpdesk",
    title: "Helpdesk Platform",
    description: "A multi-tenant helpdesk where tickets update in real time",
    longDescription: `A serverless helpdesk on AWS that several organizations can share. Tickets update live over WebSockets, each role (platform admin, organization admin, agent, client) sees only what it should, and email notifications go out through SES. Data lives in a single-table DynamoDB design, and the whole infrastructure is defined in Terraform so it can be rebuilt from scratch.`,
    technologies: ["React", "TypeScript", "AWS Lambda", "DynamoDB", "WebSocket", "Terraform"],
    image: hd1,
    images: [hd2, hd3],
    liveUrl: "https://helpdesk.joaquinpuente.dev",
    githubUrl: "",
    featured: true,
  },
  {
    id: "nyCloud",
    title: "nyCloud",
    description: "My own take on cloud file storage",
    longDescription: `A personal cloud drive in the spirit of Google Drive. Drag files in, organize them into folders, and share them with others. Sign-in runs on AWS Cognito, the backend is built with Hono, files live in S3 encrypted at rest with KMS, and metadata sits in DynamoDB.`,
    technologies: ["React", "TypeScript", "Hono", "AWS S3", "DynamoDB", "Cognito"],
    image: ny1,
    images: [ny2, ny3],
    liveUrl: "",
    githubUrl: "",
    featured: true,
  },
  {
    id: "fpMarker",
    title: "Fingerprint attendance app",
    description: "Employees clock in and out with their fingerprint",
    longDescription: `A web app connected to HID fingerprint readers so store employees can record when they arrive and leave. It was packaged to work out of the box in every store and writes straight to the central database.`,
    technologies: ["Next.js", "Java", "Spring Boot", "MySQL"],
    image: mcMarkImg,
    images: [mcRegisterImg],
    liveUrl: "",
    githubUrl: "",
    featured: true,
  },
];

export interface Experience {
  id: string;
  company: string;
  position: string;
  location: string;
  startDate: string;
  endDate: string;
  description: string;
  achievements: string[];
  technologies: string[];
  logo?: string;
  /** Shown beside the logo when the logo is an icon without the company name */
  logoText?: string;
  /** e.g. "Freelance" */
  type?: string;
}

export const experiences: Experience[] = [
  {
    id: "exp-1",
    company: "Paggo",
    position: "Full Stack Software Engineer",
    location: "Guatemala City, Guatemala",
    startDate: "2025",
    endDate: "Present",
    description:
      "I help build and improve the digital products Paggo offers its clients.",
    achievements: [
      "Built AI agents that took over back office work the team used to do by hand",
      "Added security features to the mobile app",
      "Plan and ship work in agile sprints with the product team",
    ],
    technologies: ["React", "Node.js", "Express", "MySQL", "Docker", "AWS", "Linux"],
    logo: paggoLogo,
  },
  {
    id: "exp-logiaduanas",
    company: "Logiaduanas",
    position: "Full Stack Developer",
    type: "Freelance",
    location: "Guatemala",
    startDate: "2025",
    endDate: "Present",
    description:
      "I built the core operations system Logiaduanas runs on, where every customs procedure for their clients is managed.",
    achievements: [
      "Brought their whole customs workflow into one system, with the goal of modernizing customs work in Guatemala",
      "Automated the Excel files and repetitive steps the team used to do by hand",
      "Added a chat so the team can talk with their clients inside the system",
    ],
    technologies: ["TypeScript", "Bun", "Node.js", "MySQL", "AWS"],
    logo: logiaduanasLogo,
    logoText: "Logiaduanas",
  },
  {
    id: "exp-alfoil",
    company: "Alfoil",
    position: "Full Stack Developer",
    type: "Freelance",
    location: "Guatemala",
    startDate: "2026",
    endDate: "Present",
    description:
      "I built Alfoil's core operations system so they can follow factory production in real time.",
    achievements: [
      "Real-time production tracking straight from the factory floor",
      "Inventory, HR, customers, and invoicing in one place",
    ],
    technologies: ["TypeScript", "React", "Bun", "Rust", "PostgreSQL", "Redis", "MQTT", "AWS"],
    logo: alfoilLogo,
  },
  {
    id: "exp-2",
    company: "Calzado Roy",
    position: "Full Stack Software Developer",
    location: "Guatemala City, Guatemala",
    startDate: "2024",
    endDate: "2025",
    description:
      "I built the back office software that every department used for its daily work.",
    achievements: [
      "Shipped and deployed new services without taking existing ones down",
      "Built full stack applications across several different stacks",
      "Gave IT support to all 74 stores",
    ],
    technologies: ["Javascript", "Typescript", "Angular", "NextJS", "Node.js", "Express", "Java", "Spring Boot", "Oracle", "Linux"],
    logo: calzadoRoyLogo,
  },
  {
    id: "exp-evoluciona",
    company: "Evoluciona",
    position: "Internal Technician",
    location: "Guatemala City, Guatemala",
    startDate: "2021",
    endDate: "2023",
    description:
      "I kept the company's internal technical operations in order and looked for ways to make processes more efficient.",
    achievements: [
      "Monitored the internal network and supported the technical team",
      "Rolled out new software across the company",
      "Built internal tools to keep processes under control",
    ],
    technologies: ["QNAP"],
    logo: evolucionaLogo,
  },
];

// ============================================
// CERTIFICATES CONFIGURATION
// Add your PDF certificates to public/certificates/
// ============================================

export interface Certificate {
  id: string;
  title: string;
  issuer: string;
  date?: string;
  description?: string;
  file: string; // Path to PDF file in public/certificates/
  thumbnail?: string; // Optional thumbnail image
  credentialUrl?: string; // Optional link to verify credential
}

// Add your certificates here
// Place PDF files in: public/certificates/
export const certificates: Certificate[] = [
  {
    id: "ReactMidDeveloper",
    title: "React Developer Mid level",
    issuer: "Certificates.dev",
    date: "2026",
    description: "React developer Mid level certification",
    file: "/certificates/ReactMid.pdf",
    thumbnail: certReactMid,
  },
  {
    id: "ReactJrDeveloper",
    title: "React Developer Jr level",
    issuer: "Certificates.dev",
    date: "2026",
    description: "React developer Jr level certification",
    file: "/certificates/ReactJr.pdf",
    thumbnail: certReactJr,
  },
  {
    id: "AWSCloudArchitect",
    title: "AWS Cloud Solutions Architect",
    issuer: "Amazon Web Services",
    date: "2025",
    description: "Cloud architecture and design certification",
    file: "/certificates/AWSCloudArchitect.pdf",
    thumbnail: certAws,
  },
  {
    id: "GoogleProjectManager",
    title: "Project Management",
    issuer: "Google",
    date: "2025",
    description: "Project management certification",
    file: "/certificates/ProjectManagement.pdf",
    thumbnail: certPm,
  },
  {
    id: "Udemy1",
    title: "MEAN Full-Stack Developer",
    issuer: "Udemy",
    date: "2023",
    description: "Full Stack software development using the MEAN Stack",
    file: "/certificates/MEANStackDeveloper.pdf",
    thumbnail: certMean,
  },

];

// EmailJS Configuration
// Sign up at https://www.emailjs.com/ and fill in these values
export const emailjsConfig = {
  serviceId: "service_n29pife",
  templateId: "template_h8sk9bz",
  publicKey: "KOcnU4aJgY1qD0yJs",
};

export const navigation = [
  { name: "About", href: "#about" },
  { name: "Projects", href: "#projects" },
  { name: "Certificates", href: "#certificates" },
  { name: "Experience", href: "#experience" },
  { name: "Skills", href: "#skills" },
  { name: "Contact", href: "#contact" },
];

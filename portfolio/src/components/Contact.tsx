import { useState, type FormEvent } from "react";
import emailjs from "@emailjs/browser";
import { Send, Mail, MapPin, Loader2, CheckCircle, AlertCircle } from "lucide-react";
import { personalInfo, emailjsConfig } from "../data/portfolioData";
import { Section } from "./Section";
import { revealOrder } from "../hooks/useReveal";

type FormStatus = "idle" | "sending" | "success" | "error";

export function Contact() {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    subject: "",
    message: "",
  });
  const [status, setStatus] = useState<FormStatus>("idle");
  const [errorMessage, setErrorMessage] = useState("");

  const handleSubmit = async (e: FormEvent) => {
    e.preventDefault();
    setStatus("sending");
    setErrorMessage("");

    // Check if EmailJS is configured
    if (
      emailjsConfig.serviceId === "YOUR_SERVICE_ID" ||
      emailjsConfig.templateId === "YOUR_TEMPLATE_ID" ||
      emailjsConfig.publicKey === "YOUR_PUBLIC_KEY"
    ) {
      setStatus("error");
      setErrorMessage(
        "The contact form isn't set up yet. Email me directly at the address on the left."
      );
      return;
    }

    try {
      await emailjs.send(
        emailjsConfig.serviceId,
        emailjsConfig.templateId,
        {
          from_name: formData.name,
          from_email: formData.email,
          subject: formData.subject,
          message: formData.message,
          to_name: personalInfo.name,
        },
        emailjsConfig.publicKey
      );

      setStatus("success");
      setFormData({ name: "", email: "", subject: "", message: "" });

      // Reset status after 5 seconds
      setTimeout(() => setStatus("idle"), 5000);
    } catch (error) {
      setStatus("error");
      setErrorMessage("The message didn't go through. Try again in a minute, or email me directly.");
      console.error("EmailJS error:", error);
    }
  };

  const field =
    "w-full rounded-xl bg-ink-2 px-4 py-3.5 text-bone placeholder:text-dust/60 ring-1 ring-line focus:outline-none focus:ring-2 focus:ring-magenta transition-shadow";

  return (
    <Section
      id="contact"
      title="Let's talk"
      intro="Got a project, a role, or just a question? Send me a message and I'll get back to you, usually within a couple of days."
    >
      <div className="grid lg:grid-cols-[1fr_1.3fr] gap-12 lg:gap-20">
        <div data-reveal style={revealOrder(1)} className="space-y-8">
          <div>
            <p className="text-sm font-semibold text-dust">Email</p>
            <a
              href={`mailto:${personalInfo.email}`}
              className="mt-1 inline-flex items-center gap-2 text-xl sm:text-2xl font-semibold text-bone underline decoration-magenta decoration-2 hover:text-magenta transition-colors break-all"
            >
              <Mail size={22} aria-hidden className="shrink-0" />
              {personalInfo.email}
            </a>
          </div>
          <div>
            <p className="text-sm font-semibold text-dust">Location</p>
            <p className="mt-1 inline-flex items-center gap-2 text-xl text-bone">
              <MapPin size={22} aria-hidden className="text-ember" />
              {personalInfo.location}
            </p>
          </div>
          <p className="text-dust italic max-w-[40ch]">{personalInfo.tagline}</p>
        </div>

        <form data-reveal style={revealOrder(2)} onSubmit={handleSubmit} className="space-y-5">
          <div className="grid sm:grid-cols-2 gap-5">
            <div>
              <label htmlFor="name" className="block text-sm font-semibold text-dust mb-2">
                Your name
              </label>
              <input
                type="text"
                id="name"
                name="name"
                autoComplete="name"
                required
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                className={field}
              />
            </div>
            <div>
              <label htmlFor="email" className="block text-sm font-semibold text-dust mb-2">
                Your email
              </label>
              <input
                type="email"
                id="email"
                name="email"
                autoComplete="email"
                required
                value={formData.email}
                onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                className={field}
              />
            </div>
          </div>

          <div>
            <label htmlFor="subject" className="block text-sm font-semibold text-dust mb-2">
              Subject
            </label>
            <input
              type="text"
              id="subject"
              name="subject"
              required
              value={formData.subject}
              onChange={(e) => setFormData({ ...formData, subject: e.target.value })}
              className={field}
            />
          </div>

          <div>
            <label htmlFor="message" className="block text-sm font-semibold text-dust mb-2">
              Message
            </label>
            <textarea
              id="message"
              name="message"
              required
              rows={6}
              value={formData.message}
              onChange={(e) => setFormData({ ...formData, message: e.target.value })}
              className={`${field} resize-y`}
              placeholder="Tell me a little about what you have in mind"
            />
          </div>

          <div aria-live="polite">
            {status === "success" && (
              <p className="flex items-center gap-2 rounded-xl bg-emerald-950/60 p-4 text-emerald-300">
                <CheckCircle size={20} aria-hidden />
                Message sent. I'll reply to the email you gave me.
              </p>
            )}
            {status === "error" && (
              <p className="flex items-center gap-2 rounded-xl bg-red-950/60 p-4 text-red-300">
                <AlertCircle size={20} aria-hidden />
                {errorMessage}
              </p>
            )}
          </div>

          <button
            type="submit"
            disabled={status === "sending"}
            className="inline-flex items-center justify-center gap-2 rounded-full bg-magenta px-8 py-3.5 font-semibold text-void hover:bg-ember transition-colors disabled:cursor-not-allowed disabled:opacity-60"
          >
            {status === "sending" ? (
              <>
                <Loader2 size={20} className="animate-spin" aria-hidden />
                Sending…
              </>
            ) : (
              <>
                <Send size={20} aria-hidden />
                Send message
              </>
            )}
          </button>
        </form>
      </div>
    </Section>
  );
}

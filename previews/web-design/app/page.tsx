
"use client";

import { useState } from "react";
import {
  Sparkles,
  CalendarDays,
  FileText,
  Copy,
  RotateCcw,
  ShieldCheck,
} from "lucide-react";

export default function Home() {
  const [title, setTitle] = useState("");
  const [date, setDate] = useState("");
  const [time, setTime] = useState("");
  const [venue, setVenue] = useState("");
  const [audience, setAudience] = useState("");
  const [description, setDescription] = useState("");
  const [platform, setPlatform] = useState("WhatsApp");
  const [language, setLanguage] = useState("English");
  const [tone, setTone] = useState("Friendly");
  const [announcement, setAnnouncement] = useState("");
  const [copyStatus, setCopyStatus] = useState("");

  const inputStyle =
    "w-full rounded-lg border border-slate-300 bg-white px-4 py-3 text-slate-900 outline-none focus:border-blue-600 focus:ring-2 focus:ring-blue-100";

  const labelStyle =
    "mb-2 block text-sm font-semibold text-slate-700";

  function generateAnnouncement() {
    setCopyStatus("");

    const formattedDate = new Date(
      date + "T00:00:00"
    ).toLocaleDateString(
      language === "English" ? "en-GB" : "ms-MY",
      {
        day: "numeric",
        month: "long",
        year: "numeric",
      }
    );

    const heading =
      tone === "Professional"
        ? title
        : tone === "Exciting"
        ? `🚀 ${title}!`
        : `📢 ${title}`;

    let result = "";

    if (language === "English") {
      result = `${heading}

${description}

📅 Date: ${formattedDate}
⏰ Time: ${time}
📍 Venue: ${venue}
👥 Target Audience: ${audience}

Join us and be part of an exciting learning experience!

MAHSA Information Technology Club`;
    } else {
      result = `${heading}

Butiran program:
${description}

📅 Tarikh: ${formattedDate}
⏰ Masa: ${time}
📍 Lokasi: ${venue}
👥 Sasaran: ${audience}

Jom sertai kami dalam program ini!

Kelab Teknologi Maklumat MAHSA`;
    }

    if (platform === "Email") {
      result =
        (language === "English"
          ? `Subject: Invitation to ${title}\n\nDear Students,\n\n`
          : `Subjek: Jemputan ke ${title}\n\nPara Pelajar,\n\n`) +
        result;
    }

    if (platform === "Instagram") {
      result += "\n\n#MITC #MAHSA #StudentEvents";
    }

    setAnnouncement(result);
  }

  async function copyAnnouncement() {
    try {
      await navigator.clipboard.writeText(announcement);
      setCopyStatus("Announcement copied!");
    } catch {
      setCopyStatus("Please select and copy the text manually.");
    }
  }

  function clearForm() {
    setTitle("");
    setDate("");
    setTime("");
    setVenue("");
    setAudience("");
    setDescription("");
    setPlatform("WhatsApp");
    setLanguage("English");
    setTone("Friendly");
    setAnnouncement("");
    setCopyStatus("");
  }

  return (
    <main className="min-h-screen bg-slate-100 text-slate-900">

      {/* Navigation bar */}
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-5">
          <div className="flex items-center gap-3">
            <div className="rounded-xl bg-blue-700 p-3 text-white">
              <Sparkles size={25} />
            </div>

            <div>
              <h1 className="text-xl font-bold">
                MITC AI Event Creator
              </h1>
              <p className="text-xs text-slate-500">
                MAHSA Information Technology Club
              </p>
            </div>
          </div>

          <ShieldCheck className="text-blue-700" size={26} />
        </div>
      </header>

      <div className="mx-auto max-w-7xl px-6 py-10">

        {/* Page introduction */}
        <section className="mb-10">
          <p className="mb-3 text-xs font-bold tracking-widest text-blue-700">
            SMART EVENT MANAGEMENT
          </p>

          <h2 className="text-3xl font-bold tracking-tight md:text-4xl">
            Create announcements in seconds.
          </h2>

          <p className="mt-3 max-w-2xl text-slate-600">
            Turn your event information into engaging announcements
            for WhatsApp, email and social media.
          </p>
        </section>

        <div className="grid items-start gap-6 lg:grid-cols-2">

          {/* Event details form */}
          <section className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">

            <div className="mb-6 flex items-center gap-3">
              <CalendarDays className="text-blue-700" />
              <h3 className="text-xl font-bold">Event Details</h3>
            </div>

            <form
              className="space-y-5"
              onSubmit={(e) => {
                e.preventDefault();
                generateAnnouncement();
              }}
            >

              <div>
                <label htmlFor="title" className={labelStyle}>
                  Event Title *
                </label>
                <input
                  id="title"
                  className={inputStyle}
                  placeholder="e.g. Cybersecurity Workshop"
                  value={title}
                  onChange={(e) => setTitle(e.target.value)}
                  maxLength={160}
                  required
                />
              </div>

              <div className="grid gap-4 sm:grid-cols-2">
                <div>
                  <label htmlFor="date" className={labelStyle}>
                    Event Date *
                  </label>
                  <input
                    id="date"
                    type="date"
                    className={inputStyle}
                    value={date}
                    onChange={(e) => setDate(e.target.value)}
                    required
                  />
                </div>

                <div>
                  <label htmlFor="time" className={labelStyle}>
                    Event Time *
                  </label>
                  <input
                    id="time"
                    className={inputStyle}
                    placeholder="2:00 PM - 4:00 PM"
                    value={time}
                    onChange={(e) => setTime(e.target.value)}
                    required
                  />
                </div>
              </div>

              <div>
                <label htmlFor="venue" className={labelStyle}>
                  Venue *
                </label>
                <input
                  id="venue"
                  className={inputStyle}
                  placeholder="e.g. Computer Lab 2"
                  value={venue}
                  onChange={(e) => setVenue(e.target.value)}
                  required
                />
              </div>

              <div>
                <label htmlFor="audience" className={labelStyle}>
                  Target Audience *
                </label>
                <input
                  id="audience"
                  className={inputStyle}
                  placeholder="e.g. All IT Students"
                  value={audience}
                  onChange={(e) => setAudience(e.target.value)}
                  required
                />
              </div>

              <div>
                <label htmlFor="description" className={labelStyle}>
                  Event Description *
                </label>
                <textarea
                  id="description"
                  className={inputStyle}
                  placeholder="Briefly describe your event..."
                  rows={4}
                  maxLength={2000}
                  value={description}
                  onChange={(e) => setDescription(e.target.value)}
                  required
                />
              </div>

              <div>
                <label htmlFor="platform" className={labelStyle}>
                  Announcement Platform
                </label>
                <select
                  id="platform"
                  className={inputStyle}
                  value={platform}
                  onChange={(e) => setPlatform(e.target.value)}
                >
                  <option>WhatsApp</option>
                  <option>Email</option>
                  <option>Instagram</option>
                </select>
              </div>

              <div className="grid gap-4 sm:grid-cols-2">

                <div>
                  <label htmlFor="language" className={labelStyle}>
                    Language
                  </label>
                  <select
                    id="language"
                    className={inputStyle}
                    value={language}
                    onChange={(e) => setLanguage(e.target.value)}
                  >
                    <option>English</option>
                    <option>Bahasa Melayu</option>
                  </select>
                </div>

                <div>
                  <label htmlFor="tone" className={labelStyle}>
                    Announcement Tone
                  </label>
                  <select
                    id="tone"
                    className={inputStyle}
                    value={tone}
                    onChange={(e) => setTone(e.target.value)}
                  >
                    <option>Friendly</option>
                    <option>Professional</option>
                    <option>Exciting</option>
                  </select>
                </div>

              </div>

              <button
                type="submit"
                className="flex w-full items-center justify-center gap-2 rounded-xl bg-blue-700 px-4 py-4 font-semibold text-white transition hover:bg-blue-800"
              >
                <Sparkles size={20} />
                Generate Announcement
              </button>

              <button
                type="button"
                onClick={clearForm}
                className="w-full rounded-xl border border-slate-300 py-3 text-sm font-medium text-slate-600 hover:bg-slate-100"
              >
                Clear Form
              </button>

            </form>
          </section>

          {/* Announcement preview */}
          <section className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">

            <div className="mb-6 flex items-center gap-3">
              <FileText className="text-blue-700" />
              <h3 className="text-xl font-bold">
                Generated Announcement
              </h3>
            </div>

            {announcement ? (
              <>
                <textarea
                  aria-label="Generated announcement"
                  className="min-h-100 w-full rounded-xl border border-slate-200 bg-slate-50 p-5 leading-relaxed text-slate-800"
                  value={announcement}
                  onChange={(e) => {
                    setAnnouncement(e.target.value);
                    setCopyStatus("");
                  }}
                />

                <div className="mt-4 grid gap-3 sm:grid-cols-2">

                  <button
                    onClick={copyAnnouncement}
                    className="flex items-center justify-center gap-2 rounded-lg bg-blue-700 p-3 font-medium text-white hover:bg-blue-800"
                  >
                    <Copy size={18} />
                    Copy Text
                  </button>

                  <button
                    onClick={() => {
                      setAnnouncement("");
                      setCopyStatus("");
                    }}
                    className="flex items-center justify-center gap-2 rounded-lg border border-slate-300 p-3 font-medium hover:bg-slate-100"
                  >
                    <RotateCcw size={18} />
                    Clear Preview
                  </button>

                </div>

                <p
                  role="status"
                  className="mt-3 text-center text-sm text-slate-600"
                >
                  {copyStatus}
                </p>
              </>
            ) : (
              <div className="flex min-h-100 flex-col items-center justify-center rounded-xl border-2 border-dashed border-slate-200 bg-slate-50 p-6 text-center">

                <Sparkles
                  size={48}
                  className="mb-4 text-blue-400"
                />

                <h4 className="text-lg font-semibold">
                  Your announcement starts here
                </h4>

                <p className="mt-2 max-w-xs text-sm text-slate-500">
                  Fill in the event details and click Generate
                  Announcement to create your first draft.
                </p>

              </div>
            )}

            <p className="mt-5 text-center text-xs text-slate-500">
              Prototype mode — ILMU AI integration pending.
              Review all information before publishing.
            </p>

          </section>
        </div>
      </div>

      {/* Footer */}
      <footer className="mt-8 border-t border-slate-200 bg-white p-6 text-center text-sm text-slate-500">
        MITC HUB — MAHSA University © 2026
      </footer>

    </main>
  );
}
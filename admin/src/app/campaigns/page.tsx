"use client";

import React, { useState } from "react";

export default function CampaignsPage() {
  const [cohort, setCohort] = useState("critical");
  const [channel, setChannel] = useState("call");
  const [language, setLanguage] = useState("en");
  const [queued, setQueued] = useState(false);

  const handleQueueCampaign = (e: React.FormEvent) => {
    e.preventDefault();
    setQueued(true);
    setTimeout(() => setQueued(false), 4000);
  };

  return (
    <div className="min-h-screen bg-[#FAF7F2] text-[#07101F]">
      <header className="bg-[#0B1B33] text-white px-8 py-5 flex items-center justify-between shadow-md">
        <div className="flex items-center space-x-3">
          <a
            href="/"
            className="w-10 h-10 rounded-xl bg-[#C9A66B] flex items-center justify-center text-[#0B1B33] font-bold text-xl shadow"
          >
            M
          </a>
          <div>
            <h1 className="text-xl font-bold tracking-tight">Campaigns & Dispatches</h1>
            <p className="text-xs text-[#C9A66B]">
              Automated IVR Calls, SMS Escapes & Caregiver Notifications
            </p>
          </div>
        </div>
        <a
          href="/"
          className="text-xs font-semibold px-4 py-2 rounded-lg bg-white/10 hover:bg-white/20 transition-colors"
        >
          ← Back to Dashboard
        </a>
      </header>

      <main className="max-w-4xl mx-auto px-6 py-8">
        {queued && (
          <div className="mb-6 p-4 rounded-xl bg-[#2E8B73] text-white font-medium shadow-md">
            ✓ Campaign successfully scheduled. Africa's Talking IVR call queue initialized for 14 recipients.
          </div>
        )}

        <div className="bg-white p-8 rounded-2xl border border-slate-200/80 shadow-sm">
          <h2 className="text-xl font-bold text-[#0B1B33] mb-2">
            Broadcast Targeted Reminder
          </h2>
          <p className="text-sm text-slate-500 mb-6">
            Trigger automated voice or SMS reminders with local language audio for patients who missed scheduled doses.
          </p>

          <form onSubmit={handleQueueCampaign} className="space-y-6">
            <div>
              <label className="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-2">
                Target Cohort
              </label>
              <select
                value={cohort}
                onChange={(e) => setCohort(e.target.value)}
                className="w-full px-4 py-2.5 border border-slate-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-[#0B1B33]/20"
              >
                <option value="critical">Critical (Adherence &lt; 50% or 3+ missed doses)</option>
                <option value="attention">Needs Attention (Adherence 50-75%)</option>
                <option value="morning">All Morning Doses (Scheduled between 6 AM - 10 AM)</option>
                <option value="all">Entire Enrolled Registry</option>
              </select>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-2">
                Dispatch Channel
              </label>
              <div className="grid grid-cols-3 gap-3">
                <button
                  type="button"
                  onClick={() => setChannel("call")}
                  className={`py-3 px-4 rounded-xl border text-sm font-semibold transition-all ${
                    channel === "call"
                      ? "border-[#0B1B33] bg-[#0B1B33] text-white shadow-sm"
                      : "border-slate-200 hover:border-slate-300 text-slate-700"
                  }`}
                >
                  📞 Phone Call (IVR)
                </button>
                <button
                  type="button"
                  onClick={() => setChannel("sms")}
                  className={`py-3 px-4 rounded-xl border text-sm font-semibold transition-all ${
                    channel === "sms"
                      ? "border-[#0B1B33] bg-[#0B1B33] text-white shadow-sm"
                      : "border-slate-200 hover:border-slate-300 text-slate-700"
                  }`}
                >
                  💬 SMS Alert
                </button>
                <button
                  type="button"
                  onClick={() => setChannel("both")}
                  className={`py-3 px-4 rounded-xl border text-sm font-semibold transition-all ${
                    channel === "both"
                      ? "border-[#0B1B33] bg-[#0B1B33] text-white shadow-sm"
                      : "border-slate-200 hover:border-slate-300 text-slate-700"
                  }`}
                >
                  ⚡ Call + SMS Fallback
                </button>
              </div>
            </div>

            <div>
              <label className="block text-xs font-semibold text-slate-600 uppercase tracking-wider mb-2">
                Voice / Audio Language
              </label>
              <select
                value={language}
                onChange={(e) => setLanguage(e.target.value)}
                className="w-full px-4 py-2.5 border border-slate-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-[#0B1B33]/20"
              >
                <option value="en">English (Warm, respectful prompt)</option>
                <option value="fr">French (Ton chaleureux et respectueux)</option>
                <option value="pcm">Cameroonian Pidgin English (A beg take ya medicine)</option>
              </select>
            </div>

            <div className="pt-4">
              <button
                type="submit"
                className="w-full py-3.5 bg-[#0B1B33] text-white font-bold rounded-xl hover:bg-[#0D2E4A] transition-all shadow-md"
              >
                Dispatch Campaign
              </button>
            </div>
          </form>
        </div>
      </main>
    </div>
  );
}


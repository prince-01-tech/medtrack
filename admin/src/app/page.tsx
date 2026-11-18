"use client";

import React, { useState } from "react";

interface Patient {
  id: string;
  name: string;
  phone: string;
  adherence: number;
  activeMeds: number;
  nextDose: string;
  status: "Good" | "Needs Attention" | "Critical";
}

const mockPatients: Patient[] = [
  {
    id: "p1",
    name: "Amina Diallo",
    phone: "+237 699 123 456",
    adherence: 94,
    activeMeds: 3,
    nextDose: "08:00 AM (Metformin)",
    status: "Good",
  },
  {
    id: "p2",
    name: "Jean-Paul Kamga",
    phone: "+237 677 889 900",
    adherence: 68,
    activeMeds: 2,
    nextDose: "01:00 PM (Amlodipine)",
    status: "Needs Attention",
  },
  {
    id: "p3",
    name: "Clarisse Ndongo",
    phone: "+237 655 443 322",
    adherence: 45,
    activeMeds: 4,
    nextDose: "08:00 PM (Lisinopril)",
    status: "Critical",
  },
  {
    id: "p4",
    name: "Samuel Eto'o",
    phone: "+237 690 112 233",
    adherence: 88,
    activeMeds: 1,
    nextDose: "09:00 PM (Atorvastatin)",
    status: "Good",
  },
];

export default function AdminDashboard() {
  const [patients, setPatients] = useState<Patient[]>(mockPatients);
  const [search, setSearch] = useState("");
  const [alertSent, setAlertSent] = useState<string | null>(null);

  const filtered = patients.filter(
    (p) =>
      p.name.toLowerCase().includes(search.toLowerCase()) ||
      p.phone.includes(search)
  );

  const handleSendReminder = (patientName: string) => {
    setAlertSent(patientName);
    setTimeout(() => setAlertSent(null), 3000);
  };

  return (
    <div className="min-h-screen bg-[#FAF7F2] text-[#07101F]">
      {/* Top Navbar */}
      <header className="bg-[#0B1B33] text-white px-8 py-5 flex items-center justify-between shadow-md">
        <div className="flex items-center space-x-3">
          <div className="w-10 h-10 rounded-xl bg-[#C9A66B] flex items-center justify-center text-[#0B1B33] font-bold text-xl shadow">
            M
          </div>
          <div>
            <h1 className="text-xl font-bold tracking-tight">Medtrack</h1>
            <p className="text-xs text-[#C9A66B] tracking-wide">
              Clinical & Adherence Operations Portal
            </p>
          </div>
        </div>
        <div className="flex items-center space-x-6">
          <span className="text-xs bg-emerald-900/60 text-[#2E8B73] border border-[#2E8B73]/40 px-3 py-1 rounded-full font-medium">
            ● Backend Connected (FastAPI v1)
          </span>
          <div className="flex items-center space-x-3">
            <div className="w-8 h-8 rounded-full bg-[#152135] border border-[#C9A66B] flex items-center justify-center text-xs font-semibold text-[#C9A66B]">
              DR
            </div>
            <span className="text-sm font-medium">Dr. M. Biya</span>
          </div>
        </div>
      </header>

      {/* Main Container */}
      <main className="max-w-7xl mx-auto px-6 py-8">
        {/* Banner Alert if triggered */}
        {alertSent && (
          <div className="mb-6 p-4 rounded-xl bg-[#2E8B73] text-white flex items-center justify-between shadow-lg transition-all">
            <span>
              Direct reminder & IVR call queued for <strong>{alertSent}</strong>.
            </span>
            <button
              onClick={() => setAlertSent(null)}
              className="text-white/80 hover:text-white font-bold"
            >
              ✕
            </button>
          </div>
        )}

        {/* Operational Metrics */}
        <section className="grid grid-cols-1 md:grid-cols-4 gap-5 mb-8">
          <div className="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">
              Enrolled Patients
            </span>
            <div className="mt-2 text-3xl font-extrabold text-[#0B1B33]">
              1,248
            </div>
            <span className="text-xs text-[#2E8B73] font-medium">
              ↑ 12% this month
            </span>
          </div>

          <div className="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">
              Cohort Adherence Rate
            </span>
            <div className="mt-2 text-3xl font-extrabold text-[#2E8B73]">
              86.4%
            </div>
            <span className="text-xs text-slate-500 font-medium">
              Target: 85.0%
            </span>
          </div>

          <div className="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">
              Doses Scheduled Today
            </span>
            <div className="mt-2 text-3xl font-extrabold text-[#0B1B33]">
              3,410
            </div>
            <span className="text-xs text-slate-500 font-medium">
              2,810 logged taken
            </span>
          </div>

          <div className="bg-white p-5 rounded-2xl border border-slate-200/80 shadow-sm">
            <span className="text-xs font-semibold text-slate-500 uppercase tracking-wider">
              Patients Requiring Follow-up
            </span>
            <div className="mt-2 text-3xl font-extrabold text-[#E05A5A]">
              14
            </div>
            <span className="text-xs text-[#E05A5A] font-medium">
              3 consecutive missed doses
            </span>
          </div>
        </section>

        {/* Patients Adherence Directory */}
        <section className="bg-white rounded-2xl border border-slate-200/80 shadow-sm overflow-hidden">
          <div className="px-6 py-5 border-b border-slate-100 flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div>
              <h2 className="text-lg font-bold text-[#0B1B33]">
                Patient Adherence Cohort
              </h2>
              <p className="text-xs text-slate-500">
                Real-time tracking of dose completion, schedules, and active prescriptions
              </p>
            </div>
            <div className="flex items-center space-x-3">
              <input
                type="text"
                placeholder="Search patient or phone..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                className="px-4 py-2 text-sm border border-slate-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-[#0B1B33]/20"
              />
              <button className="px-4 py-2 bg-[#0B1B33] text-white text-sm font-semibold rounded-xl hover:bg-[#0D2E4A] transition-colors">
                + Enroll Patient
              </button>
            </div>
          </div>

          <div className="overflow-x-auto">
            <table className="w-full text-left border-collapse">
              <thead>
                <tr className="bg-slate-50/60 text-xs font-semibold text-slate-500 uppercase tracking-wider border-b border-slate-100">
                  <th className="px-6 py-4">Patient</th>
                  <th className="px-6 py-4">Phone</th>
                  <th className="px-6 py-4">Adherence</th>
                  <th className="px-6 py-4">Active Meds</th>
                  <th className="px-6 py-4">Next Due Dose</th>
                  <th className="px-6 py-4">Status</th>
                  <th className="px-6 py-4 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-100 text-sm">
                {filtered.map((patient) => {
                  const statusColors = {
                    Good: "bg-[#2E8B73]/10 text-[#2E8B73] border-[#2E8B73]/20",
                    "Needs Attention":
                      "bg-[#C9A66B]/15 text-[#9A7426] border-[#C9A66B]/30",
                    Critical:
                      "bg-[#E05A5A]/10 text-[#E05A5A] border-[#E05A5A]/20",
                  }[patient.status];

                  return (
                    <tr
                      key={patient.id}
                      className="hover:bg-slate-50/50 transition-colors"
                    >
                      <td className="px-6 py-4 font-semibold text-[#0B1B33]">
                        {patient.name}
                      </td>
                      <td className="px-6 py-4 text-slate-600 font-mono text-xs">
                        {patient.phone}
                      </td>
                      <td className="px-6 py-4">
                        <div className="flex items-center space-x-2">
                          <div className="w-16 bg-slate-100 rounded-full h-2 overflow-hidden">
                            <div
                              className={`h-full rounded-full ${
                                patient.adherence >= 80
                                  ? "bg-[#2E8B73]"
                                  : patient.adherence >= 60
                                  ? "bg-[#C9A66B]"
                                  : "bg-[#E05A5A]"
                              }`}
                              style={{ width: `${patient.adherence}%` }}
                            />
                          </div>
                          <span className="font-bold text-xs">
                            {patient.adherence}%
                          </span>
                        </div>
                      </td>
                      <td className="px-6 py-4 text-slate-700">
                        {patient.activeMeds} meds
                      </td>
                      <td className="px-6 py-4 text-slate-600 text-xs">
                        {patient.nextDose}
                      </td>
                      <td className="px-6 py-4">
                        <span
                          className={`text-xs px-2.5 py-1 rounded-full font-medium border ${statusColors}`}
                        >
                          {patient.status}
                        </span>
                      </td>
                      <td className="px-6 py-4 text-right space-x-2">
                        <button
                          onClick={() => handleSendReminder(patient.name)}
                          className="px-3 py-1.5 text-xs font-semibold rounded-lg border border-[#0B1B33] text-[#0B1B33] hover:bg-[#0B1B33] hover:text-white transition-colors"
                        >
                          Send Call/SMS
                        </button>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </section>
      </main>
    </div>
  );
}

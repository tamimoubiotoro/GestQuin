'use client'

import Link from "next/link";
import { modules } from "@/lib/api"; // You will create this file

export default function Home() {
  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow px-8 py-4 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <span className="font-bold text-xl text-blue-700">Mon ERP</span>
        </div>
        <nav>
          <ul className="flex gap-6">
            {modules.map((mod) => (
              <li key={mod.key}>
                <Link href={mod.route} className="text-gray-700 hover:text-blue-700 font-medium">
                  {mod.title}
                </Link>
              </li>
            ))}
          </ul>
        </nav>
      </header>

      {/* Hero / Banner */}
      <section className="bg-blue-100 py-10 px-8 text-center">
        <h1 className="text-3xl font-bold text-blue-700 mb-2">Bienvenue sur votre espace de gestion</h1>
        <p className="text-gray-700">Accédez à tous vos modules métiers depuis un seul endroit.</p>
      </section>

      {/* Module Cards */}
      <section className="max-w-6xl mx-auto py-8 px-4 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {modules.map((mod) => (
          <div key={mod.key} className="bg-white rounded-xl shadow border p-6 flex flex-col gap-2">
            <img src={mod.img} alt={mod.title} className="h-20 object-contain mb-2" />
            <h2 className="text-xl font-bold text-blue-700">{mod.title}</h2>
            <p className="text-gray-600">{mod.description}</p>
            <Link href={mod.route} className="mt-auto btn btn-sm btn-primary w-fit">Accéder</Link>
          </div>
        ))}
      </section>

      {/* Rest of your page content */}
    </div>
  );
}
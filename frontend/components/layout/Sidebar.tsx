'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { modules } from '@/lib/api';

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="w-64 bg-gray-800 text-white p-6 min-h-screen">
      <div className="text-2xl font-bold mb-8">Mon ERP</div>
      <nav>
        <ul>
          {modules.map((mod) => (
            <li key={mod.key} className="mb-4">
              <Link
                href={mod.route}
                className={`block py-2 px-4 rounded-lg transition-colors duration-200 ${
                  pathname === mod.route
                    ? 'bg-blue-600 text-white'
                    : 'hover:bg-gray-700'
                }`}
              >
                {mod.title}
              </Link>
            </li>
          ))}
        </ul>
      </nav>
    </aside>
  );
}
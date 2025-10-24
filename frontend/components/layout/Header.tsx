'use client';

import { usePathname } from 'next/navigation';
import { modules } from '@/lib/api';

export default function Header() {
  const pathname = usePathname();
  const currentModule = modules.find(mod => mod.route === pathname);
  const title = currentModule ? currentModule.title : 'Tableau de bord';

  return (
    <header className="bg-white shadow-sm p-6">
      <h1 className="text-xl font-semibold text-gray-800">{title}</h1>
    </header>
  );
}
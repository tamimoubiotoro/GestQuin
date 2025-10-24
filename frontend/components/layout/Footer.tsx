import { modules } from '@/lib/api';
import { usePathname } from 'next/navigation';

export default function Footer() {
  return (
    <footer className="bg-gray-800 text-white text-center p-4 text-sm mt-auto">
      <p>&copy; {new Date().getFullYear()} Mon ERP. Tous droits réservés.</p>
    </footer>
  );
}
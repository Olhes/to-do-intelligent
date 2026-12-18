import "./globals.css";
import SessionProvider from "@/components/providers/SessionProvider";

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="es">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link href="https://fonts.googleapis.com/css2?family=Mytype+Script:wght@400;700&family=Marck+Script&display=swap" rel="stylesheet" />
      </head>
      <body className="animate-mac-gradient min-h-screen text-slate-100 antialiased selection:bg-fuchsia-500 selection:text-white">
        <SessionProvider>{children}</SessionProvider>
      </body>
    </html>
  );
}
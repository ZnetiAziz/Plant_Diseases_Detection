"use client"

import { useState } from "react"
import Link from "next/link"
import { usePathname } from "next/navigation"
import { Button } from "@/components/ui/button"
import { Leaf, Settings, Menu, X } from "lucide-react"

export function Navigation() {
  const [isOpen, setIsOpen] = useState(false)
  const pathname = usePathname()

  const isActive = (path: string) => pathname === path

  return (
    <nav className="sticky top-0 z-50 bg-background/80 backdrop-blur-md border-b border-border">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          <Link href="/" className="flex items-center gap-2">
            <Leaf className="h-8 w-8 text-primary" />
            <span className="text-xl font-semibold text-foreground">PlantCare Pro</span>
          </Link>

          {/* Desktop Navigation */}
          <div className="hidden md:flex items-center gap-6">
            <Link
              href="/"
              className={`transition-colors ${
                isActive("/") ? "text-primary font-medium" : "text-foreground hover:text-primary"
              }`}
            >
              Gallery
            </Link>
            <Link
              href="/diagnostic"
              className={`transition-colors ${
                isActive("/diagnostic") ? "text-primary font-medium" : "text-foreground hover:text-primary"
              }`}
            >
              Diagnostic
            </Link>
            <Link
              href="/control"
              className={`transition-colors ${
                isActive("/control") ? "text-primary font-medium" : "text-foreground hover:text-primary"
              }`}
            >
              Control
            </Link>
            <Button variant="outline" size="sm">
              <Settings className="h-4 w-4 mr-2" />
              Settings
            </Button>
          </div>

          {/* Mobile menu button */}
          <div className="md:hidden">
            <Button variant="ghost" size="sm" onClick={() => setIsOpen(!isOpen)}>
              {isOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
            </Button>
          </div>
        </div>

        {/* Mobile Navigation */}
        {isOpen && (
          <div className="md:hidden py-4 border-t border-border">
            <div className="flex flex-col gap-4">
              <Link
                href="/"
                className={`transition-colors ${
                  isActive("/") ? "text-primary font-medium" : "text-foreground hover:text-primary"
                }`}
                onClick={() => setIsOpen(false)}
              >
                Gallery
              </Link>
              <Link
                href="/diagnostic"
                className={`transition-colors ${
                  isActive("/diagnostic") ? "text-primary font-medium" : "text-foreground hover:text-primary"
                }`}
                onClick={() => setIsOpen(false)}
              >
                Diagnostic
              </Link>
              <Link
                href="/control"
                className={`transition-colors ${
                  isActive("/control") ? "text-primary font-medium" : "text-foreground hover:text-primary"
                }`}
                onClick={() => setIsOpen(false)}
              >
                Control
              </Link>
              <Button variant="outline" size="sm" className="w-fit bg-transparent">
                <Settings className="h-4 w-4 mr-2" />
                Settings
              </Button>
            </div>
          </div>
        )}
      </div>
    </nav>
  )
}

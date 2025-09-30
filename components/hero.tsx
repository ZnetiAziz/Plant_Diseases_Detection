import { Button } from "@/components/ui/button"
import { Camera, Droplets, Leaf } from "lucide-react"

export function Hero() {
  return (
    <section className="relative py-20 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto text-center">
        <div className="flex justify-center mb-6">
          <div className="p-4 bg-primary/10 rounded-full">
            <Leaf className="h-12 w-12 text-primary" />
          </div>
        </div>

        <h1 className="text-4xl sm:text-5xl lg:text-6xl font-bold text-foreground mb-6 text-balance">
          Smart Plant Care Made
          <span className="text-primary"> Simple</span>
        </h1>

        <p className="text-xl text-muted-foreground mb-8 max-w-2xl mx-auto text-pretty">
          Discover comprehensive plant care guides, get instant diagnostics from photos, and control your smart watering
          system all in one place.
        </p>

        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <Button size="lg" className="text-lg px-8">
            <Camera className="h-5 w-5 mr-2" />
            Diagnose Plant
          </Button>
          <Button variant="outline" size="lg" className="text-lg px-8 bg-transparent">
            <Droplets className="h-5 w-5 mr-2" />
            Control Watering
          </Button>
        </div>
      </div>
    </section>
  )
}

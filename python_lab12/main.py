import math
import turtle
import UniversalGravity
import Planet
import Sun
import SolarSystem
import simulation

if __name__ == '__main__':
    solar_system = SolarSystem.solarSystem()
    simulation = simulation.Simulation(solar_system, 500, 500, 200000)

    the_sun = Sun.Sun("SOL", 100000000, 15,5800,0,0)
    solar_system.addSun(the_sun)

    earth = Planet.Planet("EARTH", 47.5, 100, 75, 75.0, 0.0, 0.0, 10.0, "blue")
    solar_system.addPlanet(earth)

    v_earth_orbit = math.sqrt(UniversalGravity.UniversalGravity.g * 100000000 / 150)

    Dearth = Planet.Planet("DEARTH", 4.0, 1000.0, 150,
                   150, 0.0,
                   0.0, v_earth_orbit * .995, "green")
    solar_system.addPlanet(Dearth)

    mars = Planet.Planet("MARS", 40.5, 10, 62, 10.0, 125.0, -8,0, "red")
    solar_system.addPlanet(mars)


    simulation.run()
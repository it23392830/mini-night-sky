# mininightsky.py

from skyfield.api import load, Star
import matplotlib.pyplot as plt
from datetime import datetime
from skyfield.data import hipparcos

# Load planetary ephemeris
planets = load('de421.bsp')
earth = planets['earth']

# Timescale
ts = load.timescale()

# User input for date
date_str = input("Enter a date (YYYY-MM-DD): ")
date = datetime.strptime(date_str, "%Y-%m-%d")
t = ts.utc(date.year, date.month, date.day)

# Correct planet keys for de421.bsp
planet_keys = [
    'MERCURY BARYCENTER',
    'VENUS BARYCENTER',
    'MARS BARYCENTER',
    'JUPITER BARYCENTER',
    'SATURN BARYCENTER'
]
planet_labels = ['Mercury', 'Venus', 'Mars', 'Jupiter', 'Saturn']

planet_objects = [planets[key] for key in planet_keys]

# Get RA/Dec of planets
planet_coords = []
for planet in planet_objects:
    astrometric = earth.at(t).observe(planet)
    ra, dec, distance = astrometric.radec()
    planet_coords.append((ra.hours, dec.degrees))

with load.open(hipparcos.URL) as f:
    stars = hipparcos.load_dataframe(f)

# Take first 100 bright stars
star_coords = []
for i in range(100):
    star = Star.from_dataframe(stars.iloc[i])
    astrometric = earth.at(t).observe(star)
    ra, dec, distance = astrometric.radec()
    star_coords.append((ra.hours, dec.degrees))

# Plotting
plt.figure(figsize=(10,8))
plt.gca().set_facecolor('black')  # night sky background

# Plot stars
star_ra = [ra for ra, dec in star_coords]
star_dec = [dec for ra, dec in star_coords]
plt.scatter(star_ra, star_dec, color='white', s=10, label='Stars')

# Plot planets
planet_ra = [ra for ra, dec in planet_coords]
planet_dec = [dec for ra, dec in planet_coords]
plt.scatter(planet_ra, planet_dec, color='orange', s=100, label='Planets')

# Label planets
for ra, dec, label in zip(planet_ra, planet_dec, planet_labels):
    plt.text(ra, dec, label, color='white', fontsize=8, ha='right', va='bottom')

# Labels, legend, grid
plt.xlabel('Right Ascension (hours)')
plt.ylabel('Declination (degrees)')
plt.title(f'Night Sky on {date_str}')
plt.legend()
plt.grid(True, color='gray', linestyle='--', alpha=0.5)

# Save image
plt.savefig(f'night_sky_{date_str}.png', dpi=200)
plt.show()





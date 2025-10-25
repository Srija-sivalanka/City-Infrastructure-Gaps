import geodata
import geopandas as gpd

# Download GADM data for India at district level (ADM2)
india_adm2 = geodata.gadm(country="IND", level=2, return_gdf=True)

# Save to GeoJSON
india_adm2.to_file("data/india-districts.geojson", driver="GeoJSON")

print("✅ Saved", len(india_adm2), "districts to data/india-districts.geojson")

import networkx as nx
from haversine import haversine, Unit

class SupplyChainGraph:
    def __init__(self):
        self.graph = nx.DiGraph()
        # Mock database of GPS coordinates for common locations
        self.geo_db = {
            "Port of Rotterdam": (51.9225, 4.47917),
            "Shanghai Port": (31.2222, 121.4581),
            "New York": (40.7128, -74.0060),
            "Berlin": (52.5200, 13.4050),
            "London": (51.5074, -0.1278),
            "Tesla Mining Corp": (34.0522, -118.2437) # Los Angeles
        }

    def get_coords(self, location_name):
        return self.geo_db.get(location_name, (0, 0))

    def calculate_distance(self, loc1, loc2):
        pos1 = self.get_coords(loc1)
        pos2 = self.get_coords(loc2)
        if pos1 == (0,0) or pos2 == (0,0):
            return 1000 # Default penalty distance if unknown
        return haversine(pos1, pos2, unit=Unit.KILOMETERS)

    def add_shipment(self, supplier, origin, material, transport_mode='Sea'):
        distance = self.calculate_distance(supplier, origin)
        self.graph.add_edge(origin, supplier, 
                            material=material, 
                            distance=distance, 
                            transport=transport_mode)

    def get_bottlenecks(self):
        """
        Uses degree centrality to find nodes with high impact.
        """
        return nx.degree_centrality(self.graph)

if __name__ == "__main__":
    # scg = SupplyChainGraph()
    # scg.add_shipment("Tesla Mining Corp", "Port of Rotterdam", "Aluminum")
    # print(scg.get_bottlenecks())
    pass

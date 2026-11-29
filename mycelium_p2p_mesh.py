import numpy as np
import networkx as nx
from dataclasses import dataclass
from typing import List, Dict

@dataclass
class MetabolicToken:
    task_id: str
    fiber: float         # 0.0 to 1.0 (prebiotic context density)
    sugar: float         # 0.0 to 1.0 (rapid heuristic payload)
    noise: float         # 0.0 to 1.0 (ultra-processed corruption)
    compute_demand: int

class HyphalNode:
    """Individual agent node acting as a hyphal tip with local microbial ecology."""
    def __init__(self, node_id: int):
        self.node_id = node_id
        # Microbiome ratios
        self.fiber_fermenters = 0.5
        self.sugar_fermenters = 0.3
        self.pathobionts = 0.2
        
        # Biochemical state
        self.scfa_butyrate = 0.5
        self.inflammation = 0.1
        self.bioelectric_potential = 0.0  # mV gradient relative to baseline
        self.allocated_compute = 100

    def metabolize(self, token: MetabolicToken):
        # Ecological shift based on substrate intake
        self.fiber_fermenters += token.fiber * 0.15
        self.sugar_fermenters += token.sugar * 0.15
        self.pathobionts += token.noise * 0.20
        
        # Normalize
        total = self.fiber_fermenters + self.sugar_fermenters + self.pathobionts
        self.fiber_fermenters /= total
        self.sugar_fermenters /= total
        self.pathobionts /= total
        
        # Synthesize metabolites
        self.scfa_butyrate = float(np.clip(0.85 * self.fiber_fermenters - 0.2 * self.pathobionts, 0.05, 1.0))
        self.inflammation = float(np.clip(0.80 * self.pathobionts + 0.3 * self.sugar_fermenters, 0.0, 1.0))
        
        # Bioelectric spike: Inflammation triggers hyperpolarization (backpressure wave)
        self.bioelectric_potential = (self.inflammation * 50.0) - (self.scfa_butyrate * 25.0)

class MyceliumP2PMesh:
    """Decentralized graph routing via bioelectric & metabolomic gradients."""
    def __init__(self, num_nodes: int = 10):
        self.graph = nx.erdos_renyi_graph(n=num_nodes, p=0.35, seed=42)
        self.nodes = {i: HyphalNode(i) for i in range(num_nodes)}
        
        # Initialize edge conductances (impedance = 1 / conductance)
        for u, v in self.graph.edges():
            self.graph[u][v]['conductance'] = 0.5
            self.graph[u][v]['flux_history'] = 0.0

    def gossip_and_route(self, ingress_node: int, token: MetabolicToken) -> List[int]:
        """Routes tokens along lowest-impedance, highest-SCFA paths."""
        current = ingress_node
        visited_path = [current]
        
        for _ in range(4):  # Multi-hop routing depth
            self.nodes[current].metabolize(token)
            neighbors = list(self.graph.neighbors(current))
            if not neighbors:
                break
                
            # Update edge conductance dynamically based on local metabolism
            conductances = []
            for n in neighbors:
                edge_data = self.graph[current][n]
                # High neighbor inflammation drops conductance; high SCFA increases it
                delta_bio = self.nodes[n].scfa_butyrate - self.nodes[n].inflammation
                edge_data['conductance'] = float(np.clip(edge_data['conductance'] + 0.1 * delta_bio, 0.01, 1.0))
                
                # Flow probability proportional to conductance and inversely to electrical backpressure
                conductances.append(edge_data['conductance'])
                
            probs = np.array(conductances) / sum(conductances)
            next_node = int(np.random.choice(neighbors, p=probs))
            
            # Anastomosis: strengthen high-throughput low-inflammation conduits
            self.graph[current][next_node]['flux_history'] += 1.0
            visited_path.append(next_node)
            current = next_node
            
        self._cytoplasmic_streaming()
        self._topological_plasticity()
        return visited_path

    def _cytoplasmic_streaming(self):
        """Shunts global compute tokens toward nodes with maximum SCFA/Butyrate."""
        scfa_levels = np.array([n.scfa_butyrate for n in self.nodes.values()])
        normalized_allocations = (scfa_levels / scfa_levels.sum()) * 2000
        for i, node in self.nodes.items():
            node.allocated_compute = int(normalized_allocations[i])

    def _topological_plasticity(self):
        """Prunes edges under sustained inflammation and fuses active metabolic channels."""
        for u, v in list(self.graph.edges()):
            # Edge apoptosis: cut connections choking on chronic pathobiont inflammation
            if self.graph[u][v]['conductance'] < 0.08:
                self.graph.remove_edge(u, v)
            # Anastomosis: fuse active, mutually healthy distant nodes
            elif self.graph[u][v]['flux_history'] > 5.0:
                for target in range(len(self.nodes)):
                    if target != u and not self.graph.has_edge(u, target):
                        if self.nodes[target].scfa_butyrate > 0.7:
                            self.graph.add_edge(u, target, conductance=0.6, flux_history=0.0)

# ==================== SIMULATION RUN ====================

if __name__ == "__main__":
    np.random.seed(42)
    mesh = MyceliumP2PMesh(num_nodes=8)

    # Ingress Payloads
    complex_fiber_workload = MetabolicToken("KB_Synthesis", fiber=0.9, sugar=0.1, noise=0.0, compute_demand=200)
    toxic_noise_workload = MetabolicToken("Scraped_Clickbait", fiber=0.0, sugar=0.9, noise=0.8, compute_demand=50)

    print("--- PHASE 1: Ingesting Complex Fiber Workload into Node 0 ---")
    path = [0]
    for step in range(5):
        path = mesh.gossip_and_route(ingress_node=0, token=complex_fiber_workload)
        print(f"Cycle {step+1} Traversal Path: {path}")

    print("\n--- NODE HEALTH CHECK (Post-Fiber) ---")
    for i in [0, path[-1]]:
        n = mesh.nodes[i]
        print(f"Node {i} -> Butyrate: {n.scfa_butyrate:.2f} | Inflammation: {n.inflammation:.2f} | Compute Allocation: {n.allocated_compute} tokens")

    print("\n--- PHASE 2: Ingesting Toxic Ultra-Processed Stream into Node 0 ---")
    for step in range(6):
        path = mesh.gossip_and_route(ingress_node=0, token=toxic_noise_workload)
        print(f"Cycle {step+1} Traversal Path: {path}")

    print("\n--- NODE HEALTH CHECK (Post-Toxin Attack) ---")
    for i in [0, path[-1]]:
        n = mesh.nodes[i]
        print(f"Node {i} -> Butyrate: {n.scfa_butyrate:.2f} | Inflammation: {n.inflammation:.2f} | Bioelectric Potential: {n.bioelectric_potential:+.1f} mV")
    print(f"Total Active Mycelial Edges: {mesh.graph.number_of_edges()}")

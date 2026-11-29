# Mycelium P2P Mesh

Decentralized routing that treats agent nodes as hyphal tips. Substrate tokens shift a local microbiome (fiber fermenters, sugar fermenters, pathobionts). Metabolites set edge conductance, bioelectric backpressure, and where compute is allocated.

## Model

- **MetabolicToken**: fiber (slow, high-context work), sugar (fast heuristic payload), noise (corruption), and a compute demand.
- **HyphalNode**: metabolizes a token, renormalizes ecology, then sets butyrate (SCFA), inflammation, and bioelectric potential in mV.
- **MyceliumP2PMesh**: Erdős–Rényi graph (n=8, p=0.35, seed 42). Each hop is a conductance-weighted walk. High neighbor butyrate raises conductance; inflammation lowers it.
- **Cytoplasmic streaming**: global compute (2000 tokens) is split in proportion to butyrate.
- **Topological plasticity**: edges under conductance 0.08 are pruned. Edges with flux history above 5 try to anastomose toward nodes whose butyrate exceeds 0.7.

Routing is stochastic. `np.random.seed(42)` is set in `__main__` so the checked-in log matches a rerun. The walk itself is unchanged from the original sketch; the seed and the `if __name__` guard were added so the file can be imported without running.

## Run

```bash
pip install -r requirements.txt
python mycelium_p2p_mesh.py
```

Checked run (`run-2026-11-29.txt`, numpy seed 42):

- After five fiber cycles (`KB_Synthesis`, fiber 0.9): node 0 butyrate 0.62, inflammation 0.11, 309 compute tokens. The fifth path ended back on node 0, so both health lines are that node.
- After six toxic cycles (`Scraped_Clickbait`, sugar 0.9, noise 0.8): node 0 butyrate 0.05, inflammation 0.53, bioelectric potential +25.1 mV. Node 6: butyrate 0.31, inflammation 0.30, +7.3 mV.
- Active edges after plasticity: 15.

## Handoff

- Crosswalk: private room `cudaqxenonhub`, path `mycelium/`
- GitHub: https://github.com/igor-holt/mycelium-p2p-mesh
- Google Drive (My Drive root):
  - [mycelium_p2p_mesh.py](https://drive.google.com/file/d/1bcN98u0YocV9qQaQHuM3y-mwpcIb0Ijh/view)
  - [README](https://drive.google.com/file/d/1i6n0BpvM4XaT945HYs8RpvOaMLq2g6a8/view)
  - [requirements](https://drive.google.com/file/d/1qNAx0HjzOiDMvS3paqSuU95QVvdeNgVp/view)
  - [run log](https://drive.google.com/file/d/1rI7VKeGbjDSKlvb_JLVsvM1PLg9wdUIQ/view)


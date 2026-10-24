# Benchmark measuring styles-v1 compression
import json

def measure_compression():
    sample_nodes = [{"id": f"node_{i}", "tag": "div", "style": {"display": "flex", "color": "#111827"}} for i in range(500)]
    raw_size = len(json.dumps(sample_nodes))
    
    # Indexed style compression
    palette = [{"display": "flex", "color": "#111827"}]
    compact_nodes = [{"id": f"node_{i}", "tag": "div", "s": 0} for i in range(500)]
    compact_payload = {"palette": palette, "nodes": compact_nodes}
    compact_size = len(json.dumps(compact_payload))
    
    ratio = (1 - (compact_size / raw_size)) * 100
    print(f"Raw Size: {raw_size} bytes | Compact Size: {compact_size} bytes | Reduction: {ratio:.1f}%")

if __name__ == '__main__':
    measure_compression()

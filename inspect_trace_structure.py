"""
Inspect the actual structure of traces from Langfuse v2 API
"""

import os
import json
from datetime import datetime, timedelta, timezone
from langfuse import Langfuse
from hallucinationmonitor import fetch_traces_from_langfuse

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

def main():
    # Initialize Langfuse
    langfuse_host = os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com")
    if not langfuse_host.startswith(("http://", "https://")):
        langfuse_host = f"https://{langfuse_host}"
    
    os.environ["LANGFUSE_HOST"] = langfuse_host
    
    langfuse = Langfuse(
        public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
        secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
        host=langfuse_host
    )
    
    print("Fetching traces from last 30 days...")
    from_timestamp = datetime.now(timezone.utc) - timedelta(days=30)
    traces = fetch_traces_from_langfuse(langfuse, from_timestamp, limit=1000)
    
    print(f"Found {len(traces)} traces\n")
    
    # Look for the specific trace
    target_trace_id = "75236a225c5b0930dea2d5fc95025eb6"
    
    target_trace = None
    for trace in traces:
        trace_id = trace.get('id') if isinstance(trace, dict) else getattr(trace, 'id', None)
        if trace_id == target_trace_id:
            target_trace = trace
            break
    
    if not target_trace:
        print(f"Target trace {target_trace_id} not found")
        # Use first trace instead
        if traces:
            target_trace = traces[0]
            target_trace_id = target_trace.get('id') if isinstance(target_trace, dict) else getattr(target_trace, 'id', None)
            print(f"Using first trace instead: {target_trace_id}")
        else:
            print("No traces found")
            return
    
    print(f"\n{'='*80}")
    print(f"TRACE STRUCTURE: {target_trace_id}")
    print('='*80)
    
    # Print the full trace structure
    if isinstance(target_trace, dict):
        print("\n1. TRACE DICT KEYS:")
        print(json.dumps(list(target_trace.keys()), indent=2))
        
        print("\n2. OBSERVATIONS:")
        observations = target_trace.get('observations', [])
        print(f"Number of observations: {len(observations)}")
        
        for i, obs in enumerate(observations):
            print(f"\n--- Observation {i+1} ---")
            print(f"Keys: {list(obs.keys())}")
            print(f"Type: {obs.get('type')}")
            print(f"Name: {obs.get('name')}")
            
            # Check for output field
            if 'output' in obs:
                output_val = obs.get('output')
                print(f"Output type: {type(output_val)}")
                print(f"Output value (first 200 chars): {str(output_val)[:200]}")
            
            # Check for completion field
            if 'completion' in obs:
                completion_val = obs.get('completion')
                print(f"Completion type: {type(completion_val)}")
                print(f"Completion value (first 200 chars): {str(completion_val)[:200]}")
            
            # Check for input field
            if 'input' in obs:
                input_val = obs.get('input')
                print(f"Input type: {type(input_val)}")
                print(f"Input value (first 200 chars): {str(input_val)[:200]}")
            
            # Print all fields for GENERATIONs and TOOLs
            if obs.get('type') in ('GENERATION', 'TOOL', 'SPAN'):
                print(f"\nFull observation data:")
                print(json.dumps(obs, indent=2, default=str)[:1000])
    
    else:
        print("Trace is not a dict, it's:", type(target_trace))
        print("Available attributes:", dir(target_trace))

if __name__ == "__main__":
    main()

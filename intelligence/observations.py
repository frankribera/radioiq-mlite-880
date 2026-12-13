"""Offline candidate extraction; no claim of verified operator identity."""
import re
def candidates(text):
    return sorted(set(re.findall(r"\b[A-Z]{1,2}[0-9][A-Z]{1,3}\b",text.upper())))
def peaks(db_values,start_hz,bin_hz,threshold_db=12):
    """Local maxima above median; relative levels, not calibrated signal power."""
    from statistics import median
    if len(db_values)<3 or bin_hz<=0:return []
    floor=median(db_values)
    return sorted([{"frequency_hz":round(start_hz+i*bin_hz),"relative_db":v-floor} for i,v in enumerate(db_values[1:-1],1) if v>=db_values[i-1] and v>db_values[i+1] and v-floor>=threshold_db],key=lambda x:-x["relative_db"])

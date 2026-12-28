"""Verify all numerical calculations for CSA15 CO1 (Tasks 4, 10, and 11)."""
import math

print("=== TASK 4: Server Virtualization Consolidation ===")
servers = 12
avg_util = 0.15
target_util = 0.70
total_load_units = servers * avg_util  # equivalent full-server capacity units
hosts_avg_only = total_load_units / target_util
hosts_ceil = math.ceil(hosts_avg_only)
print(f"Total average load: {servers} * {avg_util*100:.0f}% = {total_load_units:.2f} server-equivalents")
print(f"Hosts needed (avg only @ 70%): {total_load_units:.2f} / {target_util:.2f} = {hosts_avg_only:.2f} -> {hosts_ceil} hosts")
print(f"With N+1 high-availability redundancy: {hosts_ceil + 1} hosts")
print(f"Peak-load check (12 servers @ 95% peak): {12*0.95:.2f} server-equivalents -> @80% safe cap needs {math.ceil((12*0.95)/0.80)} hosts!")
print(f"Savings vs legacy 12 servers (avg HA): {(12 - (hosts_ceil+1))/12*100:.1f}% fewer physical hosts")

print("\n=== TASK 10: Illustrative 3-Year Cost Comparison (INR, 1 Lakh = 100,000) ===")
# Transparent illustrative academic estimates (clearly labelled in report as analytical estimates, not vendor quotes)
onprem = {
    "Year 0/1 Server CapEx (12 physical servers @ INR 2.5L)": 3000000,
    "Storage, SAN/UPS, Rack & Network CapEx": 1200000,
    "Annual Power, Cooling & Space (INR 6.0L/yr x 3)": 1800000,
    "Hardware Maintenance / AMC (INR 3.6L/yr x 3)": 1080000,
    "Admin Staff Allocated (1.5 FTE @ INR 8.0L/yr x 3)": 3600000,
}
iaas = {
    "Compute VMs (4-host HA + burst autoscale, avg INR 1.35L/mo x 36)": 4860000,
    "Managed Storage, Backup & Egress (INR 0.35L/mo x 36)": 1260000,
    "Initial Migration & Setup (one-time)": 500000,
    "Admin Staff Allocated (0.8 FTE @ INR 8.0L/yr x 3)": 1920000,
}
paas_saas = {
    "SaaS Email/Collab (edu base tier + paid archive/sec, INR 0.30L/mo x 36)": 1080000,
    "PaaS App/Exam Containers + Autoscaling (INR 0.70L/mo x 36)": 2520000,
    "DBaaS (Managed PostgreSQL HA + Backup, INR 0.50L/mo x 36)": 1800000,
    "Initial Migration, API Refactoring & Training (one-time)": 650000,
    "Admin Staff Allocated (0.4 FTE @ INR 8.0L/yr x 3)": 960000,
}
for name, d in [("On-Premise (12 Servers)", onprem), ("IaaS Cloud", iaas), ("Hybrid PaaS + SaaS (Recommended)", paas_saas)]:
    tot = sum(d.values())
    print(f"\n{name}: Total 3-Yr = INR {tot:,.0f} (INR {tot/100000:.2f} Lakhs)")
    for k, v in d.items():
        print(f"  - {k}: INR {v:,.0f}")

t_on = sum(onprem.values())
t_iaas = sum(iaas.values())
t_ps = sum(paas_saas.values())
print(f"\n3-Yr Savings (PaaS+SaaS vs On-Prem): INR {t_on - t_ps:,.0f} ({(t_on - t_ps)/t_on*100:.1f}%)")
print(f"3-Yr Savings (PaaS+SaaS vs IaaS):    INR {t_iaas - t_ps:,.0f} ({(t_iaas - t_ps)/t_iaas*100:.1f}%)")

print("\n=== TASK 11: Availability & 10x Load Calculations ===")
mins_per_year = 365 * 24 * 60
hrs_per_year = 365 * 24
for sla in [0.99, 0.995, 0.999, 0.9995, 0.9999]:
    down_hrs = hrs_per_year * (1 - sla)
    down_mins = mins_per_year * (1 - sla)
    print(f"  SLA {sla*100:.2f}% -> max downtime {down_hrs:.2f} hrs/yr ({down_mins:.1f} min/yr)")
print(f"Original 12 servers peak (1x): 12 * 95% = 11.4 server-equivalents")
print(f"Day-4 10x peak load:           {11.4 * 10:.1f} server-equivalents -> @75% target = {math.ceil(114/0.75)} vCPU/node equivalents (autoscale burst, not static!)")

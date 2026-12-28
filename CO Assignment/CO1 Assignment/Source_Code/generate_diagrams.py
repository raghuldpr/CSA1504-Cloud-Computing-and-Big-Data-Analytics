import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = "/home/antigravity/CSA1504-Cloud-Computing-and-Big-Data-Analytics/CO Assignment/CO1 Assignment/Outputs/diagrams"
os.makedirs(OUT, exist_ok=True)

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 8.0

# STRICT MONOCHROME PALETTE (R == G == B)
BLK   = '#000000'
DARK  = '#262626'
MID   = '#555555'
G_HDR = '#D9D9D9'
G_MED = '#E6E6E6'
G_LT  = '#F2F2F2'
G_VLT = '#F8F8F8'
WHT   = '#FFFFFF'

def box(ax, x, y, w, h, text, fc=G_LT, ec=BLK, lw=0.9, fs=6.8, bold=False, tc=BLK, ls='-'):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.003,rounding_size=0.012",
                       facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls)
    ax.add_patch(p)
    ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=fs,
            fontweight='bold' if bold else 'normal', color=tc)

def arrow(ax, x1, y1, x2, y2, label='', lw=1.0, ls='-', lx=0, ly=0, fs=5.8):
    a = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='-|>,head_length=4,head_width=2.5',
                        color=BLK, linewidth=lw, linestyle=ls, mutation_scale=1.0)
    ax.add_patch(a)
    if label:
        ax.text((x1+x2)/2 + lx, (y1+y2)/2 + ly, label, ha='center', va='center',
                fontsize=fs, color=BLK, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.08', fc=WHT, ec='none', alpha=0.92))

# 1. Task 2: Computing Infrastructure Evolution Timeline
def make_timeline():
    fig, ax = plt.subplots(figsize=(8.6, 2.75), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.96, "Evolution of Computing Infrastructure Toward Cloud Computing", ha='center', va='top', fontsize=9.8, fontweight='bold', color=BLK)

    stages = [
        ("1950s–60s", "Mainframes", "Centralized;\ntime-sharing"),
        ("1970s", "Minicomputers", "Dept. shared;\nlower cost"),
        ("1980s", "PCs", "Personal desk;\nLAN silos"),
        ("Late 1980s", "Client–Server*", "2/3-tier;\napp servers"),
        ("1990s", "Clusters", "Tightly coupled\nLAN nodes"),
        ("Late 1990s", "Grid", "Cross-org\nresource share"),
        ("2000s", "Utility", "Pay-per-use\nmetering"),
        ("2006+", "Cloud", "Elastic pools,\nAPIs, XaaS"),
    ]
    y_axis = 0.56
    ax.plot([0.05, 0.95], [y_axis, y_axis], color=BLK, lw=1.6, zorder=1)
    xs = [0.07 + i * (0.86 / (len(stages) - 1)) for i in range(len(stages))]
    for i, (x, (era, title, desc)) in enumerate(zip(xs, stages)):
        fc = G_HDR if title in ("Client–Server*", "Cloud") else WHT
        lw = 1.4 if title in ("Client–Server*", "Cloud") else 0.9
        ax.scatter([x], [y_axis], s=48, color=BLK if i in (3, 7) else WHT, edgecolor=BLK, lw=1.2, zorder=3)
        ax.text(x, y_axis + 0.055, era, ha='center', va='bottom', fontsize=6.2, fontweight='bold', color=DARK)
        box(ax, x - 0.052, y_axis + 0.11, 0.104, 0.155, f"{title}\n{desc}", fc=fc, ec=BLK, lw=lw, fs=5.8, bold=(i in (3,7)))
        ax.plot([x, x], [y_axis + 0.015, y_axis + 0.11], color=BLK, lw=0.7)

    # Marker pointing to legacy university system
    ax.annotate("University's current 12 dedicated\nphysical servers sit here (early silos)",
                xy=(xs[3], y_axis - 0.025), xytext=(xs[3] + 0.02, 0.25),
                ha='center', fontsize=6.0, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.25', fc=G_LT, ec=BLK, lw=0.8),
                arrowprops=dict(arrowstyle='-|>', color=BLK, lw=0.9))

    # Hardware enablers bar along bottom
    box(ax, 0.02, 0.03, 0.96, 0.145,
        "Hardware Enablers:\nMulti-Core CPUs  ->  Commodity x86 Servers  ->  SSD/NVMe & Object Storage  ->  10–400 GbE Networking  ->  Hyperscale Data Centres",
        fc=G_HDR, ec=BLK, lw=0.8, fs=5.8, bold=True)

    fig.tight_layout(pad=0.2)
    fig.savefig(f"{OUT}/fig_evolution_timeline.png", dpi=220, bbox_inches='tight', facecolor=WHT)
    plt.close(fig)

# 2. Task 8: Complete Smart Campus Cloud Architecture
def make_cloud_arch():
    fig, ax = plt.subplots(figsize=(8.6, 3.65), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.97, "Smart Campus Hybrid Cloud Solution Architecture (Primary Region + DR Region)", ha='center', va='top', fontsize=9.8, fontweight='bold', color=BLK)

    # Users column
    box(ax, 0.015, 0.22, 0.14, 0.66, "", fc=G_VLT, ec=BLK, ls='--', lw=0.85)
    ax.text(0.085, 0.85, "Users (4 Campuses)", ha='center', fontsize=6.4, fontweight='bold', color=BLK)
    box(ax, 0.028, 0.66, 0.114, 0.13, "25,000 Students\n(Web / Mobile)", fc=WHT, ec=BLK, fs=6.0, bold=True)
    box(ax, 0.028, 0.49, 0.114, 0.13, "2,000 Staff &\nFaculty", fc=WHT, ec=BLK, fs=6.0, bold=True)
    box(ax, 0.028, 0.32, 0.114, 0.13, "Admin / SSO\n(MFA + IAM)", fc=G_MED, ec=BLK, fs=6.0)

    # Edge / Security + LB
    box(ax, 0.185, 0.56, 0.13, 0.26, "Edge & Security\nDNS + CDN\nWAF / DDoS\nTLS 1.3 Term.", fc=G_HDR, ec=BLK, lw=1.0, fs=6.0, bold=True)
    box(ax, 0.185, 0.27, 0.13, 0.24, "Load Balancer\n+ API Gateway\n(REST / OAuth2)\nRate Limiting", fc=G_MED, ec=BLK, lw=1.0, fs=6.0, bold=True)

    # Primary Region dashed container
    box(ax, 0.345, 0.16, 0.445, 0.74, "", fc=G_VLT, ec=BLK, ls='-', lw=1.05)
    ax.text(0.567, 0.862, "Primary Cloud Region (Multi-AZ: AZ-A & AZ-B)", ha='center', fontsize=6.0, fontweight='bold', color=BLK)

    # App tier
    box(ax, 0.362, 0.56, 0.20, 0.26, "Web / App Tier (PaaS)\nAuto-Scaled Containers\n• Exam Portal (burst)\n• LMS & Library APIs\n• Min 2 -> Max 20 pods", fc=WHT, ec=BLK, lw=0.95, fs=5.8, bold=True)
    box(ax, 0.362, 0.28, 0.20, 0.23, "SIS Tier (IaaS / VMs)\nVirtual Machines\n(Type-1 Hypervisor)\n+ Legacy Adapters\nCampus VPN Link", fc=G_LT, ec=BLK, lw=0.9, fs=5.7)

    # Data & Storage tier
    box(ax, 0.59, 0.56, 0.18, 0.26, "Database Tier (DBaaS)\nManaged PostgreSQL\nPrimary (AZ-A) +\nSync Standby (AZ-B)\nEncrypted AES-256", fc=G_HDR, ec=BLK, lw=1.0, fs=5.7, bold=True)
    box(ax, 0.59, 0.28, 0.18, 0.23, "Storage & Cache\nObject Storage (PDFs,\nbackups, LMS media)\n+ Redis Session Cache\n(Exams / Peak Auth)", fc=WHT, ec=BLK, lw=0.9, fs=5.7)

    # SaaS bar inside bottom of primary
    box(ax, 0.362, 0.175, 0.408, 0.082, "SaaS Layer (Managed):\nEmail & Collab Suite  |  Cloud SIEM  |  Push Alerts", fc=G_MED, ec=BLK, lw=0.8, fs=5.3, bold=True)

    # DR Region
    box(ax, 0.82, 0.22, 0.165, 0.66, "", fc=G_LT, ec=BLK, ls='--', lw=0.95)
    ax.text(0.902, 0.85, "DR Region (DRaaS)", ha='center', fontsize=6.4, fontweight='bold', color=BLK)
    box(ax, 0.835, 0.56, 0.135, 0.22, "Pilot-Light DB\nAsync Replica\nRPO <= 15 min\nRTO <= 30 min", fc=WHT, ec=BLK, fs=5.7, bold=True)
    box(ax, 0.835, 0.30, 0.135, 0.21, "Cross-Region\nObject Backup\nImmutable\nSnapshots", fc=WHT, ec=BLK, fs=5.7)

    # Arrows
    arrow(ax, 0.155, 0.69, 0.185, 0.69, "HTTPS", ly=0.05, fs=5.4)
    arrow(ax, 0.25, 0.56, 0.25, 0.51)
    arrow(ax, 0.315, 0.44, 0.362, 0.66, "REST", lx=-0.01, ly=0.04, fs=5.3)
    arrow(ax, 0.315, 0.37, 0.362, 0.37)
    arrow(ax, 0.562, 0.69, 0.59, 0.69, "SQL", ly=0.045, fs=5.2)
    arrow(ax, 0.562, 0.40, 0.59, 0.40)
    arrow(ax, 0.77, 0.69, 0.835, 0.69, "Async", ly=0.045, fs=5.1)
    arrow(ax, 0.77, 0.39, 0.835, 0.39, "Sync\nBkp", ly=0.05, fs=4.9)

    # Security ribbon bottom
    box(ax, 0.015, 0.025, 0.97, 0.105,
        "Cross-Cutting Security & Governance Controls:\nIAM Least-Privilege + MFA  |  KMS Encryption (AES-256 / TLS 1.3)  |  VPC Private Subnets  |  Daily Automated Backups  |  Billing Alerts",
        fc=G_HDR, ec=BLK, lw=0.8, fs=5.6, bold=True)

    fig.tight_layout(pad=0.2)
    fig.savefig(f"{OUT}/fig_cloud_architecture.png", dpi=220, bbox_inches='tight', facecolor=WHT)
    plt.close(fig)

# 3. Task 4 & Task 10: Virtualization Consolidation & 3-Year Cost Comparison (Hatched B&W)
def make_charts():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.5, 2.75), dpi=220)

    # Left: Virtualization host counts (Task 4)
    lbl1 = ['Legacy\nPhysical', 'Avg Only\n(70% cap)', 'Avg + N+1\nHA', '95% Peak\n(80% cap)']
    vals1 = [12, 3, 4, 15]
    bars1 = ax1.bar(lbl1, vals1, color=['#333333', '#A6A6A6', '#D9D9D9', '#FFFFFF'], edgecolor=BLK, linewidth=0.85, width=0.56)
    bars1[3].set_hatch('///')
    ax1.set_title("Task 4: Physical Host Estimates (12 Servers)", fontsize=8.5, fontweight='bold', color=BLK)
    ax1.set_ylabel("Physical Hosts Needed", fontsize=7.6, color=BLK)
    ax1.grid(axis='y', linestyle='--', color='#AAAAAA', alpha=0.7)
    ax1.set_axisbelow(True)
    ax1.set_ylim(0, 18.2)
    for b, v in zip(bars1, vals1):
        ax1.text(b.get_x() + b.get_width()/2, v + 0.4, f"{v}", ha='center', va='bottom', fontsize=7.3, fontweight='bold', color=BLK)
    for sp in ax1.spines.values(): sp.set_color(BLK)

    # Right: 3-Year TCO (Task 10)
    lbl2 = ['On-Premise\n(12 Servers)', 'IaaS Cloud\n(VMs + Auto)', 'Hybrid PaaS\n+ SaaS*']
    vals2 = [106.80, 85.40, 70.10]
    bars2 = ax2.bar(lbl2, vals2, color=['#333333', '#8C8C8C', '#D9D9D9'], edgecolor=BLK, linewidth=0.85, width=0.52)
    bars2[2].set_hatch('//')
    ax2.set_title("Task 10: Illustrative 3-Yr TCO (INR Lakhs)", fontsize=8.5, fontweight='bold', color=BLK)
    ax2.set_ylabel("Estimated 3-Year Cost (₹ Lakhs)", fontsize=7.6, color=BLK)
    ax2.grid(axis='y', linestyle='--', color='#AAAAAA', alpha=0.7)
    ax2.set_axisbelow(True)
    ax2.set_ylim(0, 128)
    for b, v in zip(bars2, vals2):
        ax2.text(b.get_x() + b.get_width()/2, v + 2.4, f"₹{v:.1f}L", ha='center', va='bottom', fontsize=7.1, fontweight='bold', color=BLK)
    for sp in ax2.spines.values(): sp.set_color(BLK)

    fig.tight_layout(pad=0.85)
    fig.savefig(f"{OUT}/fig_cost_and_consolidation.png", dpi=220, bbox_inches='tight', facecolor=WHT)
    plt.close(fig)

# 4. Task 11: Day-4 Adapted Multi-Tenant 10x Architecture
def make_day4():
    fig, ax = plt.subplots(figsize=(8.6, 2.75), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.96, "Task 11 — Adapted Multi-Tenant Architecture (10x Peak, 99.9% SLA, 40 Colleges)", ha='center', va='top', fontsize=9.5, fontweight='bold', color=BLK)

    box(ax, 0.02, 0.24, 0.14, 0.56, "NEW Clients\n• Mobile App\n• 40 Affiliated\n  Colleges\n• 4 Campuses\n(10x Peak Load)", fc=G_VLT, ec=BLK, ls='--', fs=5.8, bold=True)
    box(ax, 0.195, 0.24, 0.16, 0.56, "Edge & API Mgmt\nCDN (Static)\nWAF + DDoS\nAPI Gateway:\n• OAuth2/JWT\n• Tenant ID\n• Rate Limits", fc=G_HDR, ec=BLK, lw=1.0, fs=5.7, bold=True)
    box(ax, 0.39, 0.53, 0.20, 0.27, "Stateless App Tier\nManaged K8s / PaaS\nHorizontal Pod Auto\n(2 -> 150+ replicas)\nMulti-AZ Spread", fc=WHT, ec=BLK, lw=1.0, fs=5.7, bold=True)
    box(ax, 0.39, 0.24, 0.20, 0.24, "Event & Burst Tier\nFaaS (Serverless)\nFee Receipts / PDFs\n+ Message Queue\n(Decoupled Pay)", fc=G_MED, ec=BLK, fs=5.7, bold=True)
    box(ax, 0.625, 0.53, 0.18, 0.27, "Tenant-Isolated DB\nDBaaS Multi-AZ\nRow-Level Security\n(tenant_id) + Read\nReplicas + Redis", fc=G_HDR, ec=BLK, lw=1.0, fs=5.6, bold=True)
    box(ax, 0.625, 0.24, 0.18, 0.24, "Payment & Audit\nPCI-DSS Gateway\n(Tokenized, no raw\ncard stored)\nImmutable Audit", fc=WHT, ec=BLK, fs=5.6)
    box(ax, 0.84, 0.24, 0.14, 0.56, "99.9%+ HA & DR\n≤ 8.76 hr/yr max\n• Multi-AZ Sync\n• Pilot-Light DR\n• FinOps Spot/\n  Reserved Pool", fc=G_LT, ec=BLK, lw=0.95, fs=5.7, bold=True)

    arrow(ax, 0.16, 0.52, 0.195, 0.52)
    arrow(ax, 0.355, 0.66, 0.39, 0.66)
    arrow(ax, 0.355, 0.38, 0.39, 0.38)
    arrow(ax, 0.59, 0.66, 0.625, 0.66)
    arrow(ax, 0.59, 0.36, 0.625, 0.36)
    arrow(ax, 0.805, 0.52, 0.84, 0.52)

    box(ax, 0.02, 0.03, 0.96, 0.145,
        "Decision: MODIFY (Hybrid PaaS / Serverless + Multi-AZ DBaaS + API Gateway)\nAvoids paying 24x7 for 10x idle capacity while meeting 99.9% SLA & strict 40-college tenant isolation.",
        fc=G_HDR, ec=BLK, lw=0.8, fs=5.8, bold=True)

    fig.tight_layout(pad=0.2)
    fig.savefig(f"{OUT}/fig_day4_redesign.png", dpi=220, bbox_inches='tight', facecolor=WHT)
    plt.close(fig)

# 5. Task 9: Rendered Monochrome Terminal Output Snapshot from REAL Captured Log
def make_terminal_shot():
    import textwrap
    log_path = "/home/antigravity/CSA1504-Cloud-Computing-and-Big-Data-Analytics/CO Assignment/CO1 Assignment/Outputs/task9_docker_test_evidence.txt"
    with open(log_path, "r", encoding="utf-8") as f:
        lines = [ln.rstrip("\r\n") for ln in f.readlines()]
    compact = []
    prev_blank = False
    for ln in lines:
        if ln.strip() == "":
            if not prev_blank:
                compact.append("")
            prev_blank = True
        else:
            for wrapped in textwrap.wrap(ln, width=102, subsequent_indent="  "):
                compact.append(wrapped)
            prev_blank = False

    # Use figure coordinates directly so border wraps ALL lines reliably!
    n = len(compact)
    fig_h = max(4.2, 0.65 + n * 0.112)
    fig = plt.figure(figsize=(8.6, fig_h), dpi=220, facecolor=WHT)
    ax = fig.add_axes([0.01, 0.01, 0.98, 0.98])
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.add_patch(FancyBboxPatch((0.005, 0.005), 0.99, 0.99, boxstyle="square,pad=0",
                                facecolor='#F5F5F5', edgecolor=BLK, linewidth=1.1))
    hdr_h = 0.048
    ax.add_patch(FancyBboxPatch((0.005, 0.995 - hdr_h), 0.99, hdr_h, boxstyle="square,pad=0",
                                facecolor='#D9D9D9', edgecolor=BLK, linewidth=1.0))
    ax.text(0.5, 0.995 - hdr_h/2,
            "Captured Terminal Output — Docker Container & curl Tests (smart-campus-api:co1, Ubuntu 24.04)",
            ha='center', va='center', fontsize=6.9, fontweight='bold', color=BLK)

    y_top = 0.995 - hdr_h - 0.018
    y_bot = 0.022
    step = (y_top - y_bot) / max(1, n)
    for idx, ln in enumerate(compact):
        if ln:
            is_cmd = ln.startswith("$ ")
            ax.text(0.022, y_top - idx * step, ln, ha='left', va='top',
                    family='DejaVu Sans Mono', fontsize=5.35,
                    fontweight='bold' if is_cmd else 'normal', color=BLK)

    fig.savefig(f"{OUT}/fig_task9_terminal.png", dpi=220, facecolor=WHT)
    plt.close(fig)

if __name__ == "__main__":
    make_timeline()
    make_cloud_arch()
    make_charts()
    make_day4()
    make_terminal_shot()
    print("Generated 5 monochrome diagrams/charts in", OUT)

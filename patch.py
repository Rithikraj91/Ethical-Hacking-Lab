with open('logo.txt','r',encoding='utf-8') as f: LOGO=f.read().strip()
with open('module10_automation_fuzzing.html','r',encoding='utf-8') as f: H=f.read()

NEW_CSS="""
  .smooth-card{transition:all .4s cubic-bezier(.16,1,.3,1);}
  .smooth-card:hover{transform:translateY(-6px) scale(1.01);box-shadow:0 24px 40px rgba(37,99,235,.12);}
  .tip-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:20px;margin:28px 0;}
  .tip-card{background:#fff;border:1px solid #e4e4e7;border-radius:14px;padding:24px;position:relative;overflow:hidden;transition:all .35s cubic-bezier(.16,1,.3,1);}
  .tip-card:hover{transform:translateY(-4px);box-shadow:0 16px 32px rgba(0,0,0,.08);border-color:#2563eb;}
  .tip-card .tip-num{position:absolute;top:-8px;right:12px;font-size:56px;font-weight:800;opacity:.05;font-family:'Outfit',sans-serif;}
  .tip-card h4{font-family:'Outfit',sans-serif;font-weight:700;font-size:17px;margin-bottom:10px;display:flex;align-items:center;gap:8px;}
  .tip-card p{font-size:14px;color:#71717a;line-height:1.7;}
  .wl-table{width:100%;border-collapse:collapse;margin:16px 0;}
  .wl-table th{background:#f4f4f5;padding:14px 18px;text-align:left;font-family:'Outfit',sans-serif;font-size:12px;font-weight:700;text-transform:uppercase;letter-spacing:.07em;color:#71717a;border-bottom:2px solid #e4e4e7;}
  .wl-table td{padding:14px 18px;border-bottom:1px solid #f4f4f5;font-size:14px;vertical-align:top;}
  .wl-table tr:hover td{background:#fafafa;}
  .wl-table td:first-child{font-family:'JetBrains Mono',monospace;font-weight:600;color:#2563eb;font-size:13px;}
  .wl-table td:last-child{color:#71717a;line-height:1.5;}
  .badge-free{background:#f0fdf4;color:#16a34a;border:1px solid #bbf7d0;font-size:11px;font-weight:700;padding:2px 8px;border-radius:20px;font-family:'Outfit',sans-serif;}
  .badge-best{background:#eff6ff;color:#2563eb;border:1px solid #bfdbfe;font-size:11px;font-weight:700;padding:2px 8px;border-radius:20px;font-family:'Outfit',sans-serif;}
  .prompt-box{background:linear-gradient(135deg,#1e1e2e,#2a2a3e);border-radius:16px;padding:32px;margin:24px 0;position:relative;overflow:hidden;}
  .prompt-box::before{content:'AI';position:absolute;top:-10px;right:20px;font-size:80px;font-weight:800;opacity:.04;color:#fff;font-family:'Outfit',sans-serif;}
  .prompt-box h4{color:#cdd6f4;font-family:'Outfit',sans-serif;font-weight:700;font-size:18px;margin-bottom:16px;display:flex;align-items:center;gap:10px;}
  .prompt-box pre{background:rgba(0,0,0,.3);border-radius:10px;padding:20px;color:#a6e3a1;font-family:'JetBrains Mono',monospace;font-size:13px;line-height:1.7;white-space:pre-wrap;border:1px solid rgba(255,255,255,.08);}
  .prompt-copy{position:absolute;top:16px;right:16px;background:rgba(255,255,255,.1);border:none;color:rgba(255,255,255,.7);padding:8px 16px;border-radius:8px;cursor:pointer;font-family:'Outfit',sans-serif;font-weight:600;font-size:13px;transition:all .2s;}
  .prompt-copy:hover{background:rgba(255,255,255,.2);color:#fff;}
  .pipeline-wrap{background:#fff;border:1px solid #e4e4e7;border-radius:16px;overflow:hidden;margin:24px 0;box-shadow:0 2px 8px rgba(0,0,0,.05);}
  .pipeline-steps{display:flex;align-items:center;padding:20px 24px;gap:0;overflow-x:auto;}
  .pipe-step{flex:1;min-width:120px;text-align:center;padding:16px 8px;position:relative;}
  .pipe-step:not(:last-child)::after{content:'→';position:absolute;right:-12px;top:50%;transform:translateY(-50%);font-size:20px;color:#2563eb;font-weight:700;}
  .pipe-icon{font-size:28px;display:block;margin-bottom:8px;}
  .pipe-name{font-family:'Outfit',sans-serif;font-weight:700;font-size:14px;color:#18181b;}
  .pipe-desc{font-size:12px;color:#71717a;margin-top:4px;}
  .severity-row{display:flex;gap:12px;flex-wrap:wrap;margin:16px 0;}
  .sev-badge{padding:8px 16px;border-radius:8px;font-family:'Outfit',sans-serif;font-weight:700;font-size:13px;}
  .sev-critical{background:#fef2f2;color:#991b1b;border:1px solid #fecaca;}
  .sev-high{background:#fff7ed;color:#9a3412;border:1px solid #fed7aa;}
  .sev-med{background:#fefce8;color:#854d0e;border:1px solid #fef08a;}
  .sev-low{background:#f0fdf4;color:#166534;border:1px solid #bbf7d0;}
  @keyframes shimmer{0%{background-position:-200% 0}100%{background-position:200% 0}}
  .glow-border{border:1px solid transparent;background:linear-gradient(white,white) padding-box,linear-gradient(135deg,#2563eb,#8b5cf6,#ec4899) border-box;}
  .section-divider{max-width:1000px;margin:0 auto 60px;padding:0 2rem;}
  .section-divider hr{border:none;border-top:2px solid #e4e4e7;}
"""

NEW_SECTIONS="""
<div class="section-divider"><hr/></div>

<!-- ===== SECTION 4: WORDLISTS ===== -->
<section class="section fade-up" id="s4" style="max-width:1000px;margin:0 auto;padding:40px 2rem 80px;">
  <div class="section-header">
    <div class="section-num-badge" style="background:#fef3c7;color:#d97706;">04</div>
    <div>
      <div class="section-label" style="color:#d97706;">SESSION 4 · WORDLISTS</div>
      <h2 style="font-family:'Outfit',sans-serif;font-weight:800;font-size:clamp(2rem,3vw,2.5rem);">Essential Wordlists for Fuzzing</h2>
      <p class="section-subtitle">The right wordlist is everything. Here are the best ones, why they work, and how to use them.</p>
    </div>
  </div>

  <div class="what-box fade-up" style="border-left:4px solid #d97706;">
    <div class="what-icon">📖</div>
    <div>
      <h4>Why Wordlists Matter</h4>
      <p>Your fuzzing results are only as good as your wordlist. A bad wordlist misses critical endpoints. A great wordlist finds .env files, exposed git repos, admin panels, and backup files that others miss. The difference between finding a P1 bug and getting nothing often comes down to wordlist quality.</p>
    </div>
  </div>

  <div class="steps">
    <div class="step fade-up" style="border-top:3px solid #d97706;">
      <div class="step-head">
        <div class="step-badge" style="background:#d97706;color:white;">1</div>
        <h3>Top Wordlists — Ranked & Explained</h3>
      </div>
      <div class="step-body">
        <div class="table-wrap">
          <table class="wl-table">
            <thead><tr><th>Wordlist</th><th>Best For</th><th>Size</th><th>Type</th></tr></thead>
            <tbody>
              <tr><td>SecLists/Discovery/Web-Content/common.txt</td><td>Quick directory scans, broad coverage</td><td>4,723 words</td><td><span class="badge-best">BEST STARTER</span></td></tr>
              <tr><td>SecLists/Discovery/Web-Content/big.txt</td><td>Deep directory fuzzing, more coverage</td><td>20,476 words</td><td><span class="badge-free">FREE</span></td></tr>
              <tr><td>SecLists/Discovery/Web-Content/raft-large-words.txt</td><td>Most comprehensive, real-world paths</td><td>119,600 words</td><td><span class="badge-best">PRO CHOICE</span></td></tr>
              <tr><td>SecLists/Discovery/DNS/subdomains-top1million-5000.txt</td><td>Subdomain brute-forcing</td><td>5,000 words</td><td><span class="badge-free">FREE</span></td></tr>
              <tr><td>SecLists/Discovery/DNS/subdomains-top1million-110000.txt</td><td>Deep subdomain discovery</td><td>110,000 words</td><td><span class="badge-best">RECOMMENDED</span></td></tr>
              <tr><td>SecLists/Discovery/Web-Content/api/api-endpoints.txt</td><td>REST API endpoint discovery</td><td>12,000+ words</td><td><span class="badge-best">API TESTING</span></td></tr>
              <tr><td>SecLists/Fuzzing/LFI/LFI-Jhaddix.txt</td><td>Local File Inclusion (LFI) payloads</td><td>17,000+ entries</td><td><span class="badge-free">PENTEST</span></td></tr>
              <tr><td>SecLists/Passwords/Common-Credentials/top-1000.txt</td><td>Password fuzzing, login brute-force</td><td>1,000 passwords</td><td><span class="badge-free">FREE</span></td></tr>
              <tr><td>Assetnote Wordlists (wordlists.assetnote.io)</td><td>Technology-specific paths (Laravel, Spring, Rails etc.)</td><td>Millions</td><td><span class="badge-best">ELITE</span></td></tr>
            </tbody>
          </table>
        </div>
        <div class="code-block">
          <div class="code-header">
            <div class="code-dots"><span class="cd-r"></span><span class="cd-y"></span><span class="cd-g"></span></div>
            <span class="code-label">bash · Install All Wordlists</span>
            <button class="copy-btn" onclick="copyCode(this)">copy</button>
          </div>
          <pre><span class="c-comment"># Install SecLists (most popular wordlist collection)</span>
<span class="c-cmd">sudo apt install</span> <span class="c-flag">-y</span> seclists
<span class="c-comment"># Path: /usr/share/seclists/</span>

<span class="c-comment"># Or clone from GitHub for latest version</span>
<span class="c-cmd">git clone</span> <span class="c-str">https://github.com/danielmiessler/SecLists.git</span>

<span class="c-comment"># Download Assetnote wordlists (best for bug bounty)</span>
<span class="c-cmd">wget</span> <span class="c-str">https://wordlists-cdn.assetnote.io/data/manual/best-dns-wordlist.txt</span>
<span class="c-cmd">wget</span> <span class="c-str">https://wordlists-cdn.assetnote.io/data/automated/httparchive_php_2024_06_28.txt</span></pre>
        </div>
      </div>
    </div>

    <div class="step fade-up" style="border-top:3px solid #d97706;">
      <div class="step-head">
        <div class="step-badge" style="background:#d97706;color:white;">2</div>
        <h3>Create a Powerful Custom Wordlist Using AI</h3>
      </div>
      <div class="step-body">
        <p>Generic wordlists miss target-specific endpoints. AI can generate highly targeted wordlists based on the technology stack of your target. This is one of the most effective bug bounty techniques in 2024.</p>

        <div class="prompt-box">
          <button class="prompt-copy" onclick="copyPrompt(this)">Copy Prompt</button>
          <h4>🤖 AI Wordlist Generation Prompt (ChatGPT / Claude / Gemini)</h4>
          <pre id="ai-prompt-1">I am doing authorized bug bounty testing on a web application built with [TECHNOLOGY e.g., Laravel PHP / Django Python / Next.js / Spring Boot Java].

Generate a comprehensive fuzzing wordlist for directory and endpoint discovery. Include:

1. Framework-specific paths (admin panels, config files, debug endpoints)
2. Common backup file extensions (.bak, .old, .zip, .tar.gz, .sql)
3. API versioning patterns (/api/v1/, /api/v2/, /api/internal/)
4. Hidden configuration files (.env, .env.local, config.yml, settings.py)
5. Common developer mistakes (exposed .git, composer.json, package.json)
6. Authentication-related paths (/login, /admin, /dashboard, /users)
7. Sensitive file patterns (debug.log, error.log, access.log)
8. Cloud metadata paths (if applicable: /metadata, /.aws/credentials)

Output ONLY the raw paths, one per line, no explanations. Minimum 200 unique entries.</pre>
        </div>

        <div class="prompt-box" style="margin-top:16px;">
          <button class="prompt-copy" onclick="copyPrompt(this)">Copy Prompt</button>
          <h4>🎯 Target-Specific Subdomain Wordlist Prompt</h4>
          <pre id="ai-prompt-2">Target: [company-name.com]
Industry: [e.g., FinTech / E-commerce / SaaS]

Generate a wordlist of likely subdomains for this company. Think like a developer who would create these subdomains. Include:

1. Environment patterns: dev, staging, uat, prod, test, qa, demo
2. Service patterns: api, auth, login, cdn, mail, smtp, vpn, git
3. Internal tools: jira, confluence, jenkins, gitlab, grafana, kibana
4. Region-based: us, eu, asia, us-east, us-west, ap-south
5. Product-related: [guess product names based on company type]
6. Employee-facing: hr, corp, internal, employees, portal
7. Infrastructure: status, monitoring, health, metrics, prometheus

Output ONLY the subdomain prefixes, one per line (e.g., api, dev, staging).</pre>
        </div>

        <div class="code-block" style="margin-top:20px;">
          <div class="code-header">
            <div class="code-dots"><span class="cd-r"></span><span class="cd-y"></span><span class="cd-g"></span></div>
            <span class="code-label">bash · Use AI-Generated Wordlist Immediately</span>
            <button class="copy-btn" onclick="copyCode(this)">copy</button>
          </div>
          <pre><span class="c-comment"># Save AI output to file</span>
<span class="c-cmd">nano</span> ai-wordlist.txt   <span class="c-comment"># paste AI output here</span>

<span class="c-comment"># Remove duplicates and sort</span>
<span class="c-cmd">sort</span> <span class="c-flag">-u</span> ai-wordlist.txt <span class="c-flag">-o</span> ai-wordlist-clean.txt

<span class="c-comment"># Combine with SecLists for maximum coverage</span>
<span class="c-cmd">cat</span> ai-wordlist-clean.txt /usr/share/seclists/Discovery/Web-Content/common.txt \
  | <span class="c-cmd">sort</span> <span class="c-flag">-u</span> <span class="c-flag">-o</span> combined.txt

<span class="c-comment"># Use combined list with ffuf</span>
<span class="c-cmd">ffuf</span> <span class="c-flag">-u</span> <span class="c-str">https://target.com/FUZZ</span> <span class="c-flag">-w</span> combined.txt <span class="c-flag">-mc</span> <span class="c-val">200,301,302,403</span></pre>
        </div>
      </div>
    </div>
  </div>
</section>

<div class="section-divider"><hr/></div>

<!-- ===== SECTION 5: BUG BOUNTY TIPS ===== -->
<section class="section fade-up" id="s5" style="max-width:1000px;margin:0 auto;padding:40px 2rem 80px;">
  <div class="section-header">
    <div class="section-num-badge" style="background:#fdf2f8;color:#9333ea;">05</div>
    <div>
      <div class="section-label" style="color:#9333ea;">SESSION 5 · BUG BOUNTY</div>
      <h2 style="font-family:'Outfit',sans-serif;font-weight:800;font-size:clamp(2rem,3vw,2.5rem);">Advanced Bug Bounty Fuzzing Tips</h2>
      <p class="section-subtitle">Real techniques used by top hunters to find critical vulnerabilities through smart fuzzing.</p>
    </div>
  </div>

  <div class="tip-grid fade-up">
    <div class="tip-card glow-border smooth-card">
      <div class="tip-num">01</div>
      <h4>🎯 Always Fuzz 403 Endpoints</h4>
      <p>A 403 (Forbidden) response means the file EXISTS but is blocked. Use different techniques to bypass — try adding trailing slashes, URL encoding, or path traversal like <code>/admin..;/</code> or <code>/admin/%2e</code>.</p>
    </div>
    <div class="tip-card smooth-card">
      <div class="tip-num">02</div>
      <h4>🔍 Fuzz File Extensions</h4>
      <p>After finding <code>/config</code>, always re-fuzz it with extensions: <code>/config.php</code>, <code>/config.bak</code>, <code>/config.old</code>, <code>/config.json</code>, <code>/config.yml</code>. Developers often forget backup copies.</p>
    </div>
    <div class="tip-card smooth-card">
      <div class="tip-num">03</div>
      <h4>⚡ Use Auto-Calibration</h4>
      <p>Always use <code>ffuf -ac</code> (auto-calibrate) flag. This automatically detects and filters false positives based on response size, word count and line count — saves hours of manual filtering.</p>
    </div>
    <div class="tip-card smooth-card">
      <div class="tip-num">04</div>
      <h4>🌐 Subdomain Takeover via Fuzzing</h4>
      <p>After fuzzing subdomains, check each for CNAME records pointing to services like GitHub Pages, Heroku, AWS S3. If the service account doesn't exist, you can claim the subdomain — this is a subdomain takeover (P2 bug).</p>
    </div>
    <div class="tip-card smooth-card">
      <div class="tip-num">05</div>
      <h4>🔐 Fuzz Hidden API Versions</h4>
      <p>APIs often have deprecated versions still running. Fuzz for <code>/api/v1/</code>, <code>/api/v2/</code>, <code>/api/beta/</code>, <code>/api/internal/</code>. Old versions often lack modern security controls.</p>
    </div>
    <div class="tip-card smooth-card">
      <div class="tip-num">06</div>
      <h4>📂 Recursive Fuzzing Strategy</h4>
      <p>Don't just fuzz root level. Use <code>ffuf -recursion -recursion-depth 3</code>. Found <code>/api/</code>? Recurse into it. Found <code>/admin/</code>? Recurse deeper. Hidden gems are often 2-3 levels deep.</p>
    </div>
    <div class="tip-card smooth-card">
      <div class="tip-num">07</div>
      <h4>🚀 Rate Limit Smart, Not Blind</h4>
      <p>Use <code>ffuf -rate 50</code> on bug bounty targets to stay stealthy. But use <code>-t 200</code> on CTFs or authorized lab environments. Getting blocked wastes time — stay under the radar.</p>
    </div>
    <div class="tip-card smooth-card">
      <div class="tip-num">08</div>
      <h4>🧠 Tech Stack = Better Wordlist</h4>
      <p>Use <code>whatweb</code> or <code>httpx -tech-detect</code> to identify the tech stack BEFORE fuzzing. Then use Assetnote wordlists specific to that framework. A Laravel-specific wordlist on a Laravel app finds 10x more endpoints.</p>
    </div>
  </div>

  <div class="step fade-up" style="margin-top:32px;border-top:3px solid #9333ea;background:#fff;border:1px solid #e4e4e7;border-radius:16px;overflow:hidden;box-shadow:0 2px 8px rgba(0,0,0,.05);">
    <div class="step-head" style="background:#fdf2f8;">
      <div class="step-badge" style="background:#9333ea;color:white;">★</div>
      <h3>The Ultimate Bug Bounty Recon Pipeline</h3>
    </div>
    <div class="step-body">
      <p>This is the full automation pipeline top hunters use. Run this on a target and let it work while you plan your attack.</p>
      <div class="pipeline-wrap">
        <div class="pipeline-steps">
          <div class="pipe-step"><span class="pipe-icon">🌍</span><div class="pipe-name">Gobuster DNS</div><div class="pipe-desc">Find subdomains</div></div>
          <div class="pipe-step"><span class="pipe-icon">🔗</span><div class="pipe-name">httpx</div><div class="pipe-desc">Live host check</div></div>
          <div class="pipe-step"><span class="pipe-icon">⚡</span><div class="pipe-name">ffuf</div><div class="pipe-desc">Directory fuzz</div></div>
          <div class="pipe-step"><span class="pipe-icon">🎯</span><div class="pipe-name">Nuclei</div><div class="pipe-desc">Vuln scan</div></div>
          <div class="pipe-step"><span class="pipe-icon">💰</span><div class="pipe-name">Report</div><div class="pipe-desc">Bug bounty $$$</div></div>
        </div>
      </div>
      <div class="code-block">
        <div class="code-header">
          <div class="code-dots"><span class="cd-r"></span><span class="cd-y"></span><span class="cd-g"></span></div>
          <span class="code-label">bash · Full Bug Bounty Automation Script</span>
          <button class="copy-btn" onclick="copyCode(this)">copy</button>
        </div>
        <pre><span class="c-comment">#!/bin/bash</span>
<span class="c-comment"># Save as: recon.sh && chmod +x recon.sh && ./recon.sh target.com</span>
TARGET=<span class="c-val">$1</span>
<span class="c-cmd">mkdir</span> <span class="c-flag">-p</span> recon/$TARGET/{subs,live,dirs,vulns}

<span class="c-comment"># Step 1: Subdomain Discovery via Gobuster</span>
<span class="c-cmd">gobuster dns</span> <span class="c-flag">-d</span> $TARGET <span class="c-flag">-w</span> /usr/share/seclists/Discovery/DNS/subdomains-top1million-5000.txt \
  <span class="c-flag">-o</span> recon/$TARGET/subs/gobuster.txt <span class="c-flag">-q</span>

<span class="c-comment"># Step 2: Find live hosts</span>
<span class="c-cmd">cat</span> recon/$TARGET/subs/gobuster.txt | <span class="c-cmd">grep</span> Found | <span class="c-cmd">awk</span> <span class="c-str">'{print $2}'</span> \
  | <span class="c-cmd">httpx</span> <span class="c-flag">-silent</span> <span class="c-flag">-status-code</span> <span class="c-flag">-title</span> <span class="c-flag">-tech-detect</span> \
  | <span class="c-cmd">tee</span> recon/$TARGET/live/httpx.txt

<span class="c-comment"># Step 3: Directory fuzzing on all live hosts</span>
<span class="c-cmd">cat</span> recon/$TARGET/live/httpx.txt | <span class="c-cmd">awk</span> <span class="c-str">'{print $1}'</span> | <span class="c-cmd">while</span> read url; do
  <span class="c-cmd">ffuf</span> <span class="c-flag">-u</span> $url/FUZZ <span class="c-flag">-w</span> /usr/share/seclists/Discovery/Web-Content/raft-large-words.txt \
       <span class="c-flag">-ac</span> <span class="c-flag">-mc</span> 200,301,302,403 <span class="c-flag">-o</span> recon/$TARGET/dirs/$(echo $url | sed <span class="c-str">'s/[^a-zA-Z0-9]/_/g'</span>).json <span class="c-flag">-of</span> json <span class="c-flag">-silent</span>
<span class="c-cmd">done</span>

<span class="c-comment"># Step 4: Vulnerability scanning with Nuclei</span>
<span class="c-cmd">cat</span> recon/$TARGET/live/httpx.txt | <span class="c-cmd">awk</span> <span class="c-str">'{print $1}'</span> \
  | <span class="c-cmd">nuclei</span> <span class="c-flag">-t</span> cves/,exposures/,misconfiguration/ \
           <span class="c-flag">-severity</span> critical,high,medium \
           <span class="c-flag">-rate-limit</span> 50 <span class="c-flag">-o</span> recon/$TARGET/vulns/nuclei.txt

<span class="c-cmd">echo</span> <span class="c-str">"✅ Recon complete for $TARGET. Check recon/$TARGET/"</span></pre>
      </div>
    </div>
  </div>
</section>

"""

H = H.replace('</style>', NEW_CSS + '\n</style>')
H = H.replace('<footer class="footer">', NEW_SECTIONS + '\n<footer class="footer">')

nav_add = '''    <a class="nav-chip" href="#s4">Wordlists</a>
    <a class="nav-chip" href="#s5">Bug Bounty Tips</a>
  </nav>'''
H = H.replace('  </nav>', nav_add)

prompt_js = """
function copyPrompt(btn) {
  const pre = btn.nextElementSibling.nextElementSibling;
  navigator.clipboard.writeText(pre.textContent).then(() => {
    btn.textContent = 'Copied!';
    setTimeout(() => { btn.textContent = 'Copy Prompt'; }, 2000);
  });
}
"""
H = H.replace('</script>', prompt_js + '\n</script>')

with open('module10_automation_fuzzing.html','w',encoding='utf-8') as f: f.write(H)
print('Done!', len(H), 'chars')

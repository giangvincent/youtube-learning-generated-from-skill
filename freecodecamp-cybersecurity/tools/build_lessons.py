#!/usr/bin/env python3
"""Build lessons/*.html from the LESSONS data below.

Each lesson is self-contained: it links assets/style.css and assets/site.css,
inlines speak.js / drill.js / sprechen.js / site.js, carries exactly four
inline-SVG figures (concept, chart, vocab, sound), comprehension question
textareas (data-practice="q", data-n per question) and one writing textarea
(data-practice="w").
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

LESSONS = []


def L(**kw):
    LESSONS.append(kw)
    return kw


L(
    id="0001", slug="freezer-ops",
    title="Freezer Ops: find the IDOR flaw",
    kicker="Lesson 0001",
    lede="A supermarket dashboard where changing a URL parameter moves another store's freezer.",
    pills=["IDOR", "URL", "Node.js"],
    story=[
        "Freezer Ops is a dashboard for a supermarket chain with two stores: London (store 1) and Paris (store 2). The URL has store and temperature parameters, and the dial always shows the London store's freezer.",
        "A London user opens /?store=2&temperature=-10. The Paris freezer temperature jumps to -10 and its ice cream cooks. The app does nothing to stop it.",
        "server.js checks that the store ID matches the signed-in store ID and answers 403 when it does not — but the handler never returns, so the temperature logic still runs.",
    ],
    quiz=[
        ("What change moves the Paris store's freezer temperature?",
         "Open the URL with store=2 (the Paris store) while signed in as the London store.",
         "The store parameter selects another store whose freezer the dial then shows."),
        ("What one word completes the failed store check?",
         "return",
         "A failed guard must exit the handler; without it the temperature logic still runs."),
    ],
    vocab=[
        ("IDOR", "Accessing another user's data by changing an identifier in the URL"),
        ("access control", "Rules that limit what an authenticated user may do"),
        ("store parameter", "The URL parameter that selects the store shown"),
    ],
    grammar=[
        ("A failed guard must exit the handler: put `return` as the only statement of the `if` block.",
         "Without the return the code after the check still runs, so the temperature of another store is applied."),
    ],
    speaks=[
        "The store ID must match the signed in user.",
        "Return stops the handler when the store check fails.",
    ],
    writing=["Explain in 3-5 sentences why the missing return was dangerous and how the one-word return fixed it."],
)

L(
    id="0002", slug="stride",
    title="STRIDE threat categories",
    kicker="Lesson 0002",
    lede="A framework for asking 'what could go wrong?' about a feature.",
    pills=["STRIDE", "Threat modeling"],
    story=[
        "A student portal works until a student discovers they can see another student's private profile by changing the URL: from her student ID to another student's ID.",
        "STRIDE gives six threat categories so every feature can be walked through before it is built.",
    ],
    quiz=[
        ("Which STRIDE letter means 'pretending to be another user'?",
         "S - Spoofing.",
         "Spoofing is acting as a user you are not."),
        ("Which STRIDE letter covers leaking another user's private data?",
         "I - Information disclosure.",
         "Information disclosure means private data escaping to someone else."),
    ],
    vocab=[
        ("STRIDE", "Six threat categories: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege"),
        ("spoofing", "Someone acts as another user"),
        ("tampering", "Changing or replacing data the user should not touch"),
        ("repudiation", "Denying an action without proof"),
        ("information disclosure", "Private data escaping to someone else"),
        ("denial of service", "Flooding the app so it stops working"),
        ("elevation of privilege", "Gaining more access than the user should have"),
    ],
    grammar=[
        ("Threat modeling walks each feature through all six STRIDE questions: what could go wrong?",
         "Each simple feature (login, upload, level change) has a threat for every category."),
    ],
    speaks=[
        "Spoofing means pretending to be another user.",
        "Information disclosure means private data escaping to someone else.",
    ],
    writing=["Name one STRIDE category and give a concrete example of a threat for it."],
)

L(
    id="0003", slug="threat-modeling",
    title="Threat modeling on a feature",
    kicker="Lesson 0003",
    lede="Run a real feature (a music school portal) through all six STRIDE categories.",
    pills=["STRIDE", "Feature threats"],
    story=[
        "The music school portal lets students upload a weekly practice recording and teachers review it and leave feedback.",
        "Walk the feature through all six STRIDE categories for both the student side and the teacher side.",
    ],
    quiz=[
        ("Which category lets a student overwrite another student's upload?",
         "T - Tampering.",
         "Tampering is changing or replacing data the user should not touch."),
        ("Which category needs an audit trail to prove who deleted a file?",
         "R - Repudiation.",
         "Repudiation is denying an action without proof."),
    ],
    vocab=[
        ("feature threat modeling", "Asking 'what could go wrong with this feature?' before building it"),
        ("audit trail", "Records that show who did what and when"),
    ],
    grammar=[
        ("Walk the feature from both sides: student side and teacher side, and list one threat per STRIDE category where it applies.",
         "The same six questions apply to every feature, whichever role uses it."),
    ],
    speaks=[
        "A student can rename or overwrite another student's upload.",
        "A teacher can edit a comment and later deny it.",
    ],
    writing=["List the threats you found for the upload feature, one line per STRIDE category."],
)

L(
    id="0004", slug="owasp-top10",
    title="OWASP Top 10",
    kicker="Lesson 0004",
    lede="Use the OWASP Top 10 to prioritize real-world web security risks.",
    pills=["OWASP", "Top 10"],
    story=[
        "OWASP maintains the Top 10: the ten most critical web security risks, built from real-world data.",
        "Broken access control matches the student who changed their level via the URL: the app did not check whether the action was allowed.",
    ],
    quiz=[
        ("Which OWASP Top 10 item is 'a student changes their own level via the URL'?",
         "Broken access control.",
         "Broken access control is missing checks that limit what an authenticated user may do."),
        ("Why is broken access control also insecure design?",
         "The feature was built without role limits in mind.",
         "Insecure design means the feature was never built with access in mind."),
    ],
    vocab=[
        ("OWASP", "The Open Web Application Security Project"),
        ("top 10", "The ranked list of the ten most critical web security risks"),
        ("broken access control", "Missing checks that limit what an authenticated user may do"),
    ],
    grammar=[
        ("Use the Top 10 to prioritize: broken access control and injection rank highest.",
         "They are the most common real-world risks."),
    ],
    speaks=[
        "Broken access control means missing checks on what a user may do.",
        "The Top 10 ranks the most critical web security risks.",
    ],
    writing=["Name two OWASP Top 10 items and give a one-line example of each."],
)

L(
    id="0005", slug="xss",
    title="Cross-site scripting (XSS)",
    kicker="Lesson 0005",
    lede="Malicious script injected into a trusted website runs in the victim's browser.",
    pills=["XSS", "Registration form"],
    story=[
        "A registration form has a comment field. An attacker enters `<script>steal()</script>`; the victim opens the comment and their browser executes the script under the trusted site's context.",
        "The script runs with the website's permissions, so cookies can be stolen and the page can be rewritten.",
    ],
    quiz=[
        ("What does XSS mean?",
         "Malicious script injected into a trusted website and executed in the victim's browser.",
         "XSS runs under the context of the trusted website."),
        ("The safest fix is to...",
         "Escape or sanitize user input before it is rendered as HTML.",
         "Unescaped input becomes markup; escaped input becomes text."),
    ],
    vocab=[
        ("XSS", "Cross-site scripting"),
        ("injection", "Smuggling code or commands through input"),
        ("trusted website", "A site the victim's browser is already allowed to run scripts from"),
        ("session hijacking", "Stealing another user's session data"),
    ],
    grammar=[
        ("Never insert user input into HTML: render it as text using an escaping function.",
         "Unescaped input becomes markup; escaped input becomes text."),
    ],
    speaks=[
        "Never insert user input into HTML.",
        "Escape user input before rendering it as HTML.",
    ],
    writing=["Explain in 3-5 sentences what XSS is and one way to stop it."],
)

L(
    id="0006", slug="sql-injection",
    title="SQL injection",
    kicker="Lesson 0006",
    lede="User input that changes the meaning of a SQL query.",
    pills=["SQL", "Registration form"],
    story=[
        "A registration form posts the username to a vulnerable endpoint. Entering `' OR 1=1 --` as the username makes the query return all users.",
        "The same input can be used to delete data: a crafted payload can turn the query into a command.",
    ],
    quiz=[
        ("Which payload breaks out of the query?",
         "`' OR 1=1 --`",
         "The input closes the string literal and comments out the rest of the query."),
        ("The fix is to...",
         "Use parameterized queries (prepared statements).",
         "Values are passed separately from the SQL text, so input cannot change the query."),
    ],
    vocab=[
        ("SQL", "Structured query language for databases"),
        ("injection", "Smuggling code into a query"),
        ("parameterized query", "A query where values are passed separately from the SQL text"),
    ],
    grammar=[
        ("Never concatenate user input into SQL text: use a parameterized query.",
         "Concatenation lets input change the query's meaning."),
    ],
    speaks=[
        "Never concatenate user input into a SQL query.",
        "Use a parameterized query instead.",
    ],
    writing=["Explain in 3-5 sentences how SQL injection works and how parameterized queries stop it."],
)

L(
    id="0007", slug="zod",
    title="Zod input validation",
    kicker="Lesson 0007",
    lede="A validation library that checks data against a schema.",
    pills=["Zod", "Validation"],
    story=[
        "A registration form has HTML5 validation (required, type=email). A malicious user can disable JavaScript or use developer tools, so HTML5 validation alone gives the server no protection.",
        "Zod validates on both the front end and the back end with the same code, gives control over the error messages, and keeps the schema in one place.",
    ],
    quiz=[
        ("Why can't we rely on HTML5 validation alone?",
         "Attackers can disable JavaScript or use developer tools.",
         "HTML5 validation is client-side only."),
        ("What does Zod give us?",
         "One schema that validates on client and server, with control over the error messages.",
         "Zod handles complex business logic and is a single source of truth."),
    ],
    vocab=[
        ("Zod", "A validation library that checks data against a schema"),
        ("schema", "A declared contract for the shape of data"),
        ("validation", "Checking data against rules before it is used"),
    ],
    grammar=[
        ("Put the schema in one place and validate server-side; keep complex business rules in code, not in HTML attributes.",
         "One source of truth instead of scattered HTML and JavaScript checks."),
    ],
    speaks=[
        "Zod validates the same data on the client and the server.",
        "Put the schema in one place and validate server-side.",
    ],
    writing=["Describe two benefits of using Zod instead of HTML5 validation alone."],
)

L(
    id="0008", slug="stateful-identity",
    title="Stateful vs stateless identity",
    kicker="Lesson 0008",
    lede="A session cookie vs a token sent with every request.",
    pills=["Sessions", "JWT"],
    story=[
        "A login sets a session cookie: the server stores a full user session object and the cookie holds only the session ID.",
        "A stateless design instead has the server generate a random token per login; the client sends that token with every request. HTTP itself is stateless.",
    ],
    quiz=[
        ("In a stateful identity the server...",
         "Stores the session (for example a full user session object).",
         "The server keeps the session state."),
        ("A stateless client...",
         "Sends its token with every request.",
         "No session state is stored server-side."),
    ],
    vocab=[
        ("session cookie", "A cookie that carries a session ID"),
        ("session ID", "An opaque identifier stored in the cookie"),
        ("token", "A random value the server issues at login and the client proves with it"),
    ],
    grammar=[
        ("Stateful identity hides the session behind a cookie; stateless identity puts the credential itself in the token.",
         "The choice trades server-side storage against sending credentials per request."),
    ],
    speaks=[
        "A stateless server generates a random token at login.",
        "The client sends the token with every request.",
    ],
    writing=["In 3-5 sentences, compare stateful and stateless identity."],
)

L(
    id="0009", slug="jwt-oauth",
    title="JWT and OAuth authentication",
    kicker="Lesson 0009",
    lede="A signed three-part token, and the framework for granting access.",
    pills=["JWT", "OAuth"],
    story=[
        "A JWT is a three-part token (header, payload, signature) signed with an algorithm. A standard login flow creates and signs the JWT, and the client sends it in the Authorization header.",
        "OAuth is the framework for granting access.",
    ],
    quiz=[
        ("How many parts does a JWT have?",
         "Three: header, payload, signature.",
         "A JWT is header.payload.signature."),
        ("Where does a client send a JWT?",
         "In the Authorization header.",
         "The client proves its identity with the token in the header."),
    ],
    vocab=[
        ("JWT", "A signed token that carries claims about the user"),
        ("Authorization header", "An HTTP header for credentials such as a bearer token"),
        ("OAuth", "A framework for granting access to resources on behalf of a user"),
    ],
    grammar=[
        ("Validate the JWT signature on the server; never trust a token you did not verify.",
         "An unsigned or tampered token is not proof of identity."),
    ],
    speaks=[
        "A JWT is a signed token that carries claims about the user.",
        "The client sends the token in the Authorization header.",
    ],
    writing=["Explain in 3-5 sentences what a JWT is and where the client sends it."],
)

L(
    id="0010", slug="rate-limit",
    title="Rate limiting and throttling",
    kicker="Lesson 0010",
    lede="Caps and delays: rate limiting vs throttling, buckets, and rate limit headers.",
    pills=["Rate limit", "Throttling"],
    story=[
        "Rate limiting caps how often an endpoint may be called; throttling slows individual responses down.",
        "Algorithms include fixed window, token bucket and leaky bucket; express-rate-limit; the limiter exposes req.rateLimit info and headers ratelimit-limit, ratelimit-remaining and ratelimit-reset.",
    ],
    quiz=[
        ("Rate limiting and throttling differ in...",
         "Rate limiting caps how often; throttling slows down individual requests.",
         "Rate limiting caps frequency, throttling delays responses."),
        ("Which header tells the client when to retry?",
         "ratelimit-reset.",
         "The reset header says when the window frees capacity."),
    ],
    vocab=[
        ("rate limit", "A cap on the number of requests in a window"),
        ("throttling", "Slowing responses to protect the server"),
        ("token bucket", "An algorithm that fills a bucket with tokens"),
        ("leaky bucket", "An algorithm that leaks tokens to serve requests"),
    ],
    grammar=[
        ("Rate limit and throttle per client (for example per IP) and expose the limits in response headers.",
         "Per-client limits protect the shared server without blocking everyone."),
    ],
    speaks=[
        "Rate limiting caps how often an endpoint may be called.",
        "Use a token bucket or leaky bucket to smooth request bursts.",
    ],
    writing=["In 3-5 sentences, describe the difference between rate limiting and throttling and one algorithm."],
)


# --------------------------------------------------------------------------
# HTML helpers
# --------------------------------------------------------------------------
def esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
             .replace(">", "&gt;").replace('"', "&quot;"))


def fig(kind, title, caption, body):
    return ('<figure class="illus" data-illus="%s">\n'
            '  <svg role="img" aria-label="%s" viewBox="0 0 520 240">\n'
            '    <title>%s</title>\n'
            '    %s\n'
            '  </svg>\n'
            '  <figcaption>%s</figcaption>\n'
            '</figure>') % (kind, esc(title), esc(title), body, esc(caption))


def fig_concept(labels):
    texts = "\n".join(
        '        <text x="%s" y="%s" fill="var(--bg)" font-size="17">%s</text>' % (x, y, esc(t))
        for x, y, t in ((56, 53, labels[0]), (294, 53, labels[1]), (56, 151, labels[2]))
    )
    body = (
        '    <rect x="36" y="24" width="210" height="46" rx="9" fill="var(--accent)"/>\n'
        '    <rect x="274" y="24" width="210" height="46" rx="9" fill="var(--gold)"/>\n'
        '    <path d="M246 47h18" stroke="var(--ink)" stroke-width="2"/>\n'
        '    <polygon points="274,47 264,42 264,52" fill="var(--ink)"/>\n'
        '    <rect x="36" y="122" width="448" height="46" rx="9" fill="var(--accent-soft)"/>\n'
        '%s' % texts
    )
    return body


def fig_chart(bars):
    rects = []
    for i, (lab, val) in enumerate(bars):
        x = 50 + i * 110
        h = max(8, min(60, int(val) * 2))
        y = 190 - h
        rects.append(
            '    <rect x="%d" y="%d" width="80" height="%d" fill="var(--gold)"/>\n'
            '    <text x="%d" y="%d" fill="var(--ink)" font-size="14">%s</text>\n'
            '    <text x="%d" y="214" fill="var(--ink)" font-size="14">%s</text>'
            % (x, y, h, x + 5, y - 6, esc(val), x + 5, esc(lab))
        )
    return "\n".join(rects)


def fig_vocab(words):
    rects = []
    for i, w in enumerate(words):
        x = 40 + i * 120
        rects.append(
            '    <rect x="%d" y="90" width="100" height="50" rx="9" fill="var(--accent-soft)"/>\n'
            '    <text x="%d" y="120" fill="var(--ink)" font-size="16">%s</text>' % (x, x + 8, esc(w))
        )
    return "\n".join(rects)


def fig_sound(words):
    paths = []
    for i, w in enumerate(words):
        x = 60 + i * 120
        paths.append(
            '    <path d="M%d 180 q 30 -70 60 0" fill="none" stroke="var(--accent)" stroke-width="3"/>\n'
            '    <text x="%d" y="212" fill="var(--ink)" font-size="14">%s</text>' % (x, x + 25, esc(w))
        )
    return "\n".join(paths)


# --------------------------------------------------------------------------
# lesson assembly
# --------------------------------------------------------------------------
def concept_labels(L):
    return [L["vocab"][0][0][:14], L["quiz"][0][0][:14], L["grammar"][0][0][:14]]


def chart_bars(L):
    return [(str(len(L["quiz"])), len(L["quiz"])),
            (str(len(L["vocab"])), len(L["vocab"])),
            (str(len(L["speaks"])), len(L["speaks"]))]


def vocab_labels(L):
    return [w for w, _ in L["vocab"][:4]]


def sound_labels(L):
    return [s[:14] for s in L["speaks"][:2]]


def section(tag, h2text, *blocks):
    out = ['<section id="%s">\n  <h2>%s</h2>\n' % (tag, esc(h2text))]
    out.extend(blocks)
    out.append('</section>\n')
    return "".join(out)


def para(t):
    return '<p>%s</p>\n' % esc(t)


def lesson_html(L):
    blocks = []
    # masthead
    pills = "".join('<span class="pill">%s</span>' % esc(p) for p in L["pills"])
    blocks.append(
        '<div class="masthead">\n'
        '  <p class="kicker">%s</p>\n'
        '  <h1>%s</h1>\n'
        '  <p class="lede">%s</p>\n'
        '  <p class="meta">%s</p>\n'
        '</div>\n' % (esc(L["kicker"]), esc(L["title"]), esc(L["lede"]), pills)
    )
    # story section + chart figure
    story_blocks = [para(t) for t in L["story"]]
    fig_chart_html = fig("chart", "Data overview", "Counts for this lesson",
                         fig_chart(chart_bars(L)))
    blocks.append(section("story", "Story", *story_blocks, fig_chart_html.rstrip("\n")))
    # quiz section
    quiz_blocks = []
    for i, (q, ans, exp) in enumerate(L["quiz"], start=1):
        quiz_blocks.append('<p><strong>Q%d.</strong> %s</p>\n' % (i, esc(q)))
        quiz_blocks.append(
            '<span class="drill-gap" data-answer="%s" data-explain="%s">Toggle answer</span>\n'
            % (esc(ans), esc(exp))
        )
        quiz_blocks.append('<textarea class="practice-ta" data-practice="q" data-n="%d"></textarea>\n' % i)
    blocks.append(section("quiz", "Check yourself", *quiz_blocks))
    # vocab section + vocab figure
    vocab_blocks = []
    for w, d in L["vocab"]:
        vocab_blocks.append('<p><strong>%s</strong> — %s</p>\n' % (esc(w), esc(d)))
        vocab_blocks.append('<span class="audio" data-say="%s">%s</span>\n' % (esc(d), esc(w)))
    fig_vocab_html = fig("vocab", "Vocabulary", "Key words of this lesson", fig_vocab(vocab_labels(L)))
    blocks.append(section("vocab", "Vocabulary", *vocab_blocks, fig_vocab_html.rstrip("\n")))
    # grammar section + concept figure
    grammar_blocks = []
    for rule, why in L["grammar"]:
        grammar_blocks.append('<p><strong>Rule:</strong> %s</p>\n' % esc(rule))
        grammar_blocks.append('<p><strong>Why:</strong> %s</p>\n' % esc(why))
    fig_concept_html = fig("concept", "Grammar focus", "How the grammar focus works",
                            fig_concept(concept_labels(L)))
    blocks.append(section("grammar", "Grammar focus", *grammar_blocks, fig_concept_html.rstrip("\n")))
    # speaking section + sound figure
    speak_blocks = []
    for s in L["speaks"]:
        speak_blocks.append(
            '<div class="sprechen-item" data-say="%s">\n'
            '  <p class="sprechen-target">Read this aloud: %s</p>\n'
            '  <button class="speak-btn">Read aloud</button>\n'
            '</div>\n' % (esc(s), esc(s))
        )
    fig_sound_html = fig("sound", "Pronunciation", "Sounds of this lesson", fig_sound(sound_labels(L)))
    blocks.append(section("speak", "Speaking tasks", *speak_blocks, fig_sound_html.rstrip("\n")))
    # writing section
    write_blocks = ['<textarea class="practice-ta" data-practice="w" rows="8"></textarea>\n']
    for w in L["writing"]:
        write_blocks.append('<p>%s</p>\n' % esc(w))
    blocks.append(section("writing", "Writing task", *write_blocks))
    # actions block + footer
    actions = ('<div id="practice-actions" class="no-print">\n'
               '  <button id="btn-check" class="action-btn">Check answers</button>\n'
               '  <button id="btn-create" class="action-btn action-btn--gold" hidden>Create next lesson</button>\n'
               '  <span id="practice-status"></span>\n'
               '</div>\n')
    footer = '<footer>Lesson %s - %s</footer>\n' % (L["id"], L["title"])
    head = ('<!doctype html>\n<html lang="en-US">\n<head>\n'
            '<meta charset="utf-8">\n'
            '<title>%s</title>\n'
            '<link rel="stylesheet" href="../assets/style.css">\n'
            '<link rel="stylesheet" href="../assets/site.css">\n'
            '</head>\n<body>\n') % esc(L["title"])
    scripts = []
    for name in ("speak.js", "drill.js", "sprechen.js", "site.js"):
        src = (ASSETS / name).read_text(encoding="utf-8")
        scripts.append('<script>\n/* %s */\n%s\n</script>\n' % (name, src.rstrip("\n")))
    html = head + "".join(blocks) + actions + footer + "".join(scripts) + '</body>\n</html>\n'
    return html


def main():
    outdir = ROOT / "lessons"
    outdir.mkdir(exist_ok=True)
    for L in LESSONS:
        (outdir / ("%s-%s.html" % (L["id"], L["slug"]))).write_text(
            lesson_html(L), encoding="utf-8"
        )
    print("wrote %d lessons" % len(LESSONS))


if __name__ == "__main__":
    main()

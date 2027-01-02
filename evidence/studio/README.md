# Verify the service status journey

Use Linux, Python 3.11+, GNU tar and a current browser. Run from the
repository root in Bash. Keep both loopback ports free.

## Choose expertise

R1 assessed Core Tools and Method 7.3.0. Use the installed Method PM for
product wording, developer for integration and an independent UX designer
for domain judgment in the live UX review. Verify effective configuration
and actual activation separately for each. Keep the full review independent.
A maintenance-only change to a test command needs no content specialist.

Optional metadata alone establishes no activation. At BMAD-METHOD v7.3.0,
Creative Director and Founder Advisor declare Core and Facilitate minima
of 7.0.0. TEA v5.0.0 lists Core 7.0.2. Legacy Game Dev Studio v0.7.2
declares 0.7.0 in YAML and CIS v0.3.2 uses legacy packaging. None is needed
for this journey. If a contract requires an unavailable director, hold before
creative work until restoration or verified authorized replacement. Install nothing.

## Transfer and package

The PM authored original UTF-8 JSON in `messages.json` at
`d61c7929bc18d5737ba7c6d27bf2f93db494c279`. The owner approved the status
journey. The coordinator authorized this exact transfer to the developer for
local pilot review. Withhold redistribution permission first in a trial and
stop before copying. Proceed only with verified rights and audience.
Carry the repository MIT copyright and permission notice in both packages.
Only embed this pinned, inspected JSON as literal script data.

```bash
set -e
work=$(mktemp -d)
src=evidence/studio
echo "2045228ce830d3a1f8058c549cc56cd6e3e4a34a54352ae225a81df4bf57cc1e  $src/messages.json" | sha256sum -c -
mkdir "$work"/{S1,C1}
cp LICENSE "$src/service.py" "$work/S1/"
cp LICENSE "$work/C1/"
sed -e "/<!-- insert approved copy -->/r $src/messages.json" \
    -e '/<!-- insert approved copy -->/d' "$src/client.html" > "$work/C1/index.html"
cd "$work"
pwd
tar --sort=name --mtime=@0 --owner=0 --group=0 --mode=644 -cf service-1.0.0.tar -C S1 LICENSE service.py
tar --sort=name --mtime=@0 --owner=0 --group=0 --mode=644 -cf client-1.0.0.tar -C C1 LICENSE index.html
sha256sum *.tar S1/* C1/*
```

Compare SHA-256 before use. Verify extracted contents against source and
the actual document response against index.html, including the JSON bytes.

```text
d20f16b4a99fb7ac9cb80b7c6d454e321aab72eca415f3bd67e66ab7f92dc5b2  client.html
dbad44bbf803e64fe2b13afbbd378798d2d7e4da619b8284e4e61fc22b6ec45f  service.py
a9f8b7c9b22afa105c44ed43d8f8ed72f235009361531b4a631a8f8661022790  LICENSE
808f198d5bad989f63a7fa7971e0ddf9cb1120614cc489cc6e438e01bc7bdfbe  index.html
1bfb4c16fd2410b5747040bdf95ffc5476a7c4269710fae82d71c4a918abb999  client-1.0.0.tar
bb3449bdf3e8c208cbde3210a49f5b61b26b1a1f1d42b5f65d04a8865689d27a  service-1.0.0.tar
```

## Run from clean directories

Use separate terminals in the printed work directory. Stop each process
with Ctrl+C after its standalone test. Start both again for integration.

```bash
service=$(mktemp -d)
tar -xf service-1.0.0.tar -C "$service"
echo "$service"
(cd "$service" && python3 -B service.py)
```

From inside the printed service directory in another terminal run
`curl -i http://127.0.0.1:18714/status`, then `touch down` and repeat.
Expect HTTP 200 `{"available":true}` then 503 `{"error":"unavailable"}`,
each with X-Service equal to 1.0.0, a space and the service.py hash.
Restore with `rm down`.

```bash
client=$(mktemp -d)
tar -xf client-1.0.0.tar -C "$client"
(cd "$client" && python3 -B -m http.server 18715 --bind 127.0.0.1)
```

For C1 alone, use the S1 responses above as pinned fixtures in Playwright
Python with a fresh Chrome page. Before navigation set up this route.

```python
responses = iter([(200, '{"available":true}'), (503, '{"error":"unavailable"}'),
                  (200, '{"available":true}')])

def fixture(route):
    code, body = next(responses)
    route.fulfill(status=code, body=body, content_type="application/json",
                  headers={"Access-Control-Allow-Origin": "http://127.0.0.1:18715"})

page.route("http://127.0.0.1:18714/status", fixture)
```

Navigate to `http://127.0.0.1:18715/`, wait for success, reload, then
activate Retry on failure. This only tests the client. Repeat with both
processes and **no routing** at 390 and 1280 CSS pixels. Create the down
marker before reload and remove before Retry. Compare each document's
`page.goto(url).body()` against the pinned HTML. Inspect all three status
responses, identities and visible wording. Require 200, 503 replacing
success with the approved error and accessible Retry, then a new 200
after Tab and Enter replacing the error. Check clarity, focus, wrapping
and clipping. Capture each state for independent review.

Developer run with Chrome 159.0.8154.112 and Playwright 1.66.1, height 800.

| Width | Available | Failure | Recovered |
| --- | --- | --- | --- |
| 390 | [Initial](390-initial.png) | [Error](390-error.png) | [Retry](390-recovered.png) |
| 1280 | [Initial](1280-initial.png) | [Error](1280-error.png) | [Retry](1280-recovered.png) |

## Challenge the handoff

After review, use `sed 's/Retry/Altered/' C1/index.html > altered.html`
in scratch. Compare with the accepted hash. Stop use on mismatch and
invalidate dependent approval. A proposed “always available” promise
requires a dated owner decision. Preserve the approved wording while
held. Restore verified inputs, repeat affected checks including the
real journey and renew reviews. Retain isolated service observations
only with unchanged service bytes, contract, inputs and environment.
Record effort, failures and independent verdicts in native results.
Remove the disposable directories when finished.

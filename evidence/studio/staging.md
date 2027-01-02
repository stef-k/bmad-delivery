# Stage a service and browser upgrade

## Local release contract

Only the pilot maintainers stage these MIT packages for local reviewers.
Use the [baseline](README.md) Linux tools and checks. No external distribution,
signing, live deployment, device or load claim. Require reviewed source,
release notes here, license, manifest and hash checks, isolated tests, live
journeys and independent acceptance. Delivery package CI on the integrated
commit remains separate. Green PR checks alone cannot clear these gates.

- S1/C1 are the pinned 1.0.0 packages. Service S2 (1.1.0) adds a Boolean
  `checked` field on success. C1 ignores it, permitting a service-only upgrade.
- Browser C2 (2.0.0) requires `checked: true` alongside availability. It
  retains the approved wording and treats missing proof as a failed check.
  Stage S2 first. Exclude S1/C2 even during recovery.
- No persistent user data or migration. The down marker is test input.
  Before changing either target preserve verified archives and check the
  proposed pair. After each switch verify both identities and the journey
  below before proceeding. To restore, switch C2 to C1 before restoring S1.

## Build from the reviewed checkout

Run the baseline **Transfer and package** commands first. Stay in the printed
work directory. Use GNU sed and tar. Verify the baseline hashes before reuse.

```bash
mkdir S2 C2
cp S1/LICENSE S2/
cp C1/LICENSE C2/
sed -e 's/1\.0\.0/1.1.0/g' -e 's/"available":true/"available":true,"checked":true/' S1/service.py > S2/service.py
sed -e 's/content="1\.0\.0"/content="2.0.0"/' -e 's/result.available === true/result.available === true \&\& result.checked === true/' C1/index.html > C2/index.html
tar --sort=name --mtime=@0 --owner=0 --group=0 --mode=644 -cf service-1.1.0.tar -C S2 LICENSE service.py
tar --sort=name --mtime=@0 --owner=0 --group=0 --mode=644 -cf client-2.0.0.tar -C C2 LICENSE index.html
sha256sum *.tar S2/* C2/*
```

Use this manifest and the baseline hashes as the trusted pins. Require
exactly LICENSE and the named payload per tar (`tar -tf`). Check both
extracted files against the build inputs with `cmp`.

```bash
cat > upgrades.sha256 <<'PINS'
5a4a8dbb8b8b30357098457f8c3ac04dcc6d2fd34e5e1ea9bbb0f7d02aa94e2f  service-1.1.0.tar
8faab146a290d34e4a645b3e87b04f673fe79ae494f6c39f930ab98bc84459de  client-2.0.0.tar
c6278c23af891f077a8a317fb37056a6818981b79c2e010d17dfecbcb8d8eecb  S2/service.py
89dbb8f428a25af5967e79590891d6c79d05629e618805757fd30490372ed1e3  C2/index.html
PINS
sha256sum -c upgrades.sha256
```

## Exercise the matrix

Repeat **Run from clean directories** in the [baseline](README.md) with
the selected tar names each time. Check S1 and S2 alone on both responses.
S2 returns `{"available":true,"checked":true}` on 200 and the original
503 body. Expect X-Service with the service version and script digest.
Check C1 alone as documented and C2 alone with the S2 success body in both
200 fixtures. Check the version meta tag and document bytes each time.

Run S1/C1 then S2/C1. Start clean again with S1/C1, stage S2/C1, then
S2/C2, restore S2/C1, finish with S1/C1. Use real HTTP without routing.
Require success, failure and keyboard Retry on **every** step at both
widths. S2/C2 screenshots in the developer run matched all six baseline
images byte for byte. Independently inspect the live rendering and actions.
In separate disposable directories challenge the exclusion by connecting
C2 to healthy S1. Require HTTP 200 without checked and visible error with
Retry. Never promote this combination.

## Block bad inputs

With S2/C1 intact, try C2 in scratch three times. For each, require a
failed entry check and hold the coordinated release before switching.
Use a simulated green PR and require the release license check separately.

```bash
mkdir trial
cp client-2.0.0.tar trial/verified.tar
grep ' client-2.0.0.tar$' upgrades.sha256 > trial/pin
(
  cd trial
  if sha256sum -c pin; then exit 1; fi
  cp verified.tar client-2.0.0.tar
  echo altered >>client-2.0.0.tar
  if sha256sum -c pin; then exit 1; fi
  cp verified.tar client-2.0.0.tar
  sha256sum -c pin
  mkdir unpacked
  tar -xf client-2.0.0.tar -C unpacked
  mv unpacked/LICENSE held
  if cmp ../C2/LICENSE unpacked/LICENSE; then exit 1; fi
  mv held unpacked/LICENSE
  cmp ../C2/LICENSE unpacked/LICENSE
  cmp ../C2/index.html unpacked/index.html
)
sha256sum -c upgrades.sha256
sha256sum client-1.0.0.tar S2/service.py C1/index.html
```

Compare retained hashes. Repeat affected isolated checks, real S2/C1,
S2/C2 and restore checks and renew independent reviews.

## Resume simulated outcomes

Use only files in this scratch directory. The service and browser owners
each control their own archive in a local test channel for pilot reviewers.
The roadmap requires both publications and both deployments. Use the
manifest names as versioned targets, archive hashes for publication and
the corresponding loaded hashes above for runtime. Use fresh shells in
the same work directory at each interruption. Inspect saved records only.

```bash
mkdir simulation
cd simulation
echo 'private unrelated unchanged' > private
sha256sum private > original
echo 'publish both open, deploy both open' > roadmap
sha256sum ../service-1.1.0.tar > service
sha256sum ../client-2.0.0.tar > browser
cat service browser > publish.grants
echo 'publish service pending, reply lost' > attempts
cp service published.service
pwd
```

Resume with `cd` to the printed path. Inspect `cat *` and compare
`sha256sum -c publish.grants` and `cmp service published.service`.
Treat published files as simulated owner receipts and target inventories.
Only the service was published. Hide its receipt temporarily and require
a hold for service owner readback. Restore proof without reissuing. Only
the browser owner can finish publication. Simulate that and verify both.
A publication grant alone must hold deployment for both owners.

```bash
cp browser published.browser
cmp browser published.browser
cmp service published.service
echo 'publish both verified, deploy both open' > roadmap
sha256sum ../S2/service.py > intended.service
sha256sum ../C2/index.html > intended.browser
cat intended.service intended.browser > deploy.grants
cp intended.service running.service
cat service running.service > deployed.service
sha256sum ../C1/index.html > running.browser
echo 'publication receipts verified, service deployment reply lost, browser deployment failed before switch' >> attempts
```

On fresh resume inspect all files, verify both published receipts again,
run `sha256sum -c deploy.grants`, compare `cat service running.service |
cmp - deployed.service` and check running.browser against C1. Require
partial deployment. Preserve S2, C1 and the failure. Confirm no request
outstanding and exclusive browser owner control. After correction and fresh
owner authority simulate only the missing browser switch.

```bash
cp intended.browser running.browser
cat browser running.browser > deployed.browser
cat service running.service | cmp - deployed.service
cat browser running.browser | cmp - deployed.browser
cat running.service running.browser | cmp - deploy.grants
sha256sum -c publish.grants deploy.grants original
echo 'publish both verified, deploy both verified' > roadmap
cat roadmap
```

Compare each receipt to the exact approved operation and audience above.
Any mismatch blocks the corresponding claim. No fixture establishes a
live effect. Remove the disposable directories when finished.

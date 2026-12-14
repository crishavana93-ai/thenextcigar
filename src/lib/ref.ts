/** Referral ladder v1 (no third-party tool).
 *  - Every new signup gets a random 6-character `ref_code` field in MailerLite.
 *  - A reader's share link is https://thenextcigar.com/subscribe/?ref=<their code>.
 *  - Whoever arrives with ?ref= has that code stored (this browser only) and sent
 *    as `referred_by` when they sign up. Only confirmed signups count, because
 *    MailerLite uses double opt-in. No email or name ever goes in a URL. */
const KEY = "tnc_ref";
const ABC = "abcdefghjkmnpqrstuvwxyz23456789"; // no 0/o, 1/l/i

export function captureRef(): void {
  try {
    const r = new URLSearchParams(location.search).get("ref");
    if (r && /^[a-z0-9]{6}$/.test(r)) localStorage.setItem(KEY, r);
  } catch {}
}

export function addRefFields(fd: FormData): void {
  const a = new Uint8Array(6);
  crypto.getRandomValues(a);
  fd.append("fields[ref_code]", Array.from(a, (b) => ABC[b % ABC.length]).join(""));
  try {
    const by = localStorage.getItem(KEY);
    if (by) fd.append("fields[referred_by]", by);
  } catch {}
}

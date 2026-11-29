# Polar → Brevo: Lapis news from the checkout

Every Lapis product on Polar has an optional checkbox **Send me Lapis news** (custom field `lapis-news`)
and the benefit **Getting started with Lapis**, whose note Polar puts in the order confirmation email.
So every customer gets the getting-started instructions; only those who tick the box get the newsletter,
and only after they confirm by email (double opt-in).

`worker.js` is the small Cloudflare Worker that passes the ticked boxes to Brevo.

## Deploy (about 10 minutes)

1. **Brevo**: SMTP & API › API keys › Generate a new API key (name: "Polar webhook"). Copy it.
   Note the id of the double opt-in template (Templates; the form uses "Default Template Double opt-in confirmation").
2. **Cloudflare**: Workers & Pages › Create › Worker › name `lapis-news-webhook` › Deploy, then Edit code,
   paste `worker.js`, Deploy. Settings › Variables and secrets:
   - secret `BREVO_API_KEY` = the Brevo key
   - text `BREVO_LIST_ID` = `3`, `BREVO_DOI_TEMPLATE_ID` = the template id,
     `REDIRECT_URL` = `https://lapis.jupiteraudio.org/news/confirmed/`
3. **Polar**: Settings › Webhooks › Add endpoint: URL = the Worker's address
   (`https://lapis-news-webhook.<your-account>.workers.dev`), format **Raw**, events **order.created** and
   **order.paid**. Copy the secret Polar shows and add it in Cloudflare as secret `POLAR_WEBHOOK_SECRET`.
4. **Test**: take the free Non-commercial licence with an address of yours and tick the box. Brevo sends the
   confirmation email; after the click the address is on the "Lapis news" list. Polar › Webhooks shows each
   delivery and the Worker's answer.

Nothing is stored in the Worker. Orders without the tick are ignored. The signature check follows Polar's own
SDK (`@polar-sh/sdk`, webhooks).

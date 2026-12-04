# TJR page intent and cutover

| Customer question | Landing page |
|---|---|
| Who fits bathrooms around Baildon and can I speak to the fitter? | Homepage |
| What does a full bathroom refit involve? | /services |
| Would a level-access shower suit my room? | /wetrooms |
| Can TJR handle specialist wall or floor tiling? | /tiling |
| What does the finished work look like? | /projects |
| Does TJR cover Leeds and can I see a local installation? | /bathroom-fitters-leeds and /projects#leeds-shower-room |
| Does TJR work around Shipley or Bradford? | /bathroom-fitters-shipley and /bathroom-fitters-bradford |
| What do previous customers say? | /reviews |
| How do I discuss my project with TJR? | /contact |

Keep existing clean paths. The Krystal .htaccess redirects HTTP and www to the HTTPS apex, /index.html to /, and older .html requests to their extensionless paths, including /contact.html to /contact. Preserve email DNS and verify the TJR Microsoft Forms response and its notification to the TJR Outlook account before switching DNS. Separate plumbershipley.co.uk redirects in this directory are for its own document root at an approved cutover.

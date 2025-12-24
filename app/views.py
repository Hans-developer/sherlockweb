# app_name/views.py
from django.shortcuts import render
from .forms import UsernameForm
import requests # Necesitarás instalar 'requests' (pip install requests)

# Diccionario simple que mapea un nombre de sitio a su patrón de URL
# **OJO**: Esto es una simplificación. Sherlock usa una lista mucho más grande.
SITE_PATTERNS = {
    # 1-10. Redes Sociales y Microblogging
    "Twitter (X)": "https://twitter.com/{}",
    "Instagram": "https://www.instagram.com/{}",
    "Facebook": "https://www.facebook.com/{}",
    "LinkedIn (Perfiles públicos)": "https://www.linkedin.com/in/{}",
    "TikTok": "https://www.tiktok.com/@{}",
    "Pinterest": "https://www.pinterest.com/{}/",
    "Snapchat (Add Link)": "https://snapchat.com/add/{}",
    "Tumblr": "https://{}.tumblr.com/",
    "Mastodon (Ejemplo Genérico)": "https://mastodon.social/@{}",
    "Gab": "https://gab.com/{}/",

    # 11-15. Desarrollo de Código y Tecnología
    "GitHub": "https://github.com/{}",
    "GitLab": "https://gitlab.com/{}",
    "Stack Overflow": "https://stackoverflow.com/users/{}",
    "CodePen": "https://codepen.io/{}",
    "Medium": "https://medium.com/@{}",

    # 16-20. Video y Streaming
    "YouTube (Canal URL)": "https://www.youtube.com/@{}",
    "Twitch": "https://www.twitch.tv/{}",
    "Vimeo": "https://vimeo.com/{}",
    "Patreon": "https://www.patreon.com/{}",
    "OnlyFans": "https://onlyfans.com/{}/",

    # 21-25. Foros y Comunidades
    "Reddit": "https://www.reddit.com/user/{}",
    "Discord (Ejemplo)": "https://discord.com/users/{}",
    "Steam (Perfil Personalizado)": "https://steamcommunity.com/id/{}",
    "Quora": "https://www.quora.com/profile/{}",
    "Disqus": "https://disqus.com/by/{}/",

    # 26-30. Música y Audio
    "SoundCloud": "https://soundcloud.com/{}",
    "Spotify (Ejemplo de Perfil)": "https://open.spotify.com/user/{}",
    "Bandcamp": "https://bandcamp.com/{}",
    "Last.fm": "https://www.last.fm/user/{}",
    "ReverbNation": "https://www.reverbnation.com/{}/",

    # 31-35. Fotografía y Arte Visual
    "Flickr": "https://www.flickr.com/photos/{}/",
    "500px": "https://500px.com/p/{}",
    "ArtStation": "https://www.artstation.com/{}",
    "Behance": "https://www.behance.net/{}",
    "Unsplash (Ejemplo de Perfil)": "https://unsplash.com/@{}",

    # 36-40. Negocios y Economía
    "Crunchbase (Ejemplo)": "https://www.crunchbase.com/person/{}",
    "Product Hunt": "https://www.producthunt.com/@{}",
    "Freelancer": "https://www.freelancer.com/u/{}",
    "Upwork": "https://www.upwork.com/freelancers/~{}",
    "Yelp (Ejemplo de Usuario)": "https://www.yelp.com/user_details?userid={}",

    # 41-45. Compras y Estilo de Vida
    "Etsy": "https://www.etsy.com/shop/{}",
    "eBay (Ejemplo de Perfil)": "https://www.ebay.com/usr/{}",
    "Amazon (Ejemplo de Perfil)": "https://www.amazon.com/gp/profile/{}",
    "Uber Eats (Ejemplo)": "https://ubereats.com/user/{}",
    "Depop": "https://www.depop.com/{}/",

    # 46-50. Otros Nichos y Plataformas Generales
    "About.me": "https://about.me/{}",
    "Academia.edu": "https://independent.academia.edu/{}",
    "ResearchGate": "https://www.researchgate.net/profile/{}",
    "Carousell": "https://www.carousell.com/{}",
    "We Heart It": "https://weheartit.com/{}",
}


def search_username(request):
    results = []
    
    if request.method == 'POST':
        form = UsernameForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            
            # 
            
            for site, pattern in SITE_PATTERNS.items():
                url = pattern.format(username)
                is_found = False
                
                # --- Lógica de Búsqueda (Simulación) ---
                try:
                    # Hacemos una petición GET a la URL.
                    # El timeout es para no esperar eternamente.
                    response = requests.get(url, timeout=5)
                    
                    # Si el código de estado es 200 (OK), asumimos que el perfil existe.
                    # Sherlock y herramientas similares usan chequeos más sofisticados
                    # (ej. buscar texto "Página no encontrada" en el contenido).
                    if response.status_code == 200:
                        is_found = True
                    
                    # Si es 404, asumimos que no existe (es lo más común).
                    # Otros códigos (403, 500) se pueden tratar como "Error/No encontrado".
                    
                except requests.exceptions.RequestException:
                    # Captura errores de conexión, DNS, timeout, etc.
                    pass 
                # ----------------------------------------
                
                results.append({
                    'site': site,
                    'url': url,
                    'found': is_found
                })
    else:
        form = UsernameForm()

    context = {
        'form': form,
        'results': results,
    }
    return render(request, 'busqueda/search.html', context)
"""
Seed data pour la base de données e-commerce cosmétiques premium
"""

CATEGORIES_SEED = [
    {
        "category_id": "cat_cils",
        "name": "Cils & Regard",
        "slug": "cils-regard",
        "description": "Mascaras, sérums de croissance et soins pour sublimer votre regard",
        "image_url": "https://images.unsplash.com/photo-1631214524020-7e18db7f7b11?w=800",
        "parent_id": None,
        "order": 1,
        "active": True
    },
    {
        "category_id": "cat_masques",
        "name": "Masques & Gommages",
        "slug": "masques-gommages",
        "description": "Masques purifiants, hydratants et gommages doux pour une peau éclatante",
        "image_url": "https://images.unsplash.com/photo-1596755389378-c31d21fd1273?w=800",
        "parent_id": None,
        "order": 2,
        "active": True
    },
    {
        "category_id": "cat_soins",
        "name": "Soins Visage",
        "slug": "soins-visage",
        "description": "Sérums, crèmes et huiles pour une routine beauté complète",
        "image_url": "https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=800",
        "parent_id": None,
        "order": 3,
        "active": True
    },
    {
        "category_id": "cat_accessoires",
        "name": "Accessoires",
        "slug": "accessoires",
        "description": "Pinceaux, éponges et outils pour une application parfaite",
        "image_url": "https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=800",
        "parent_id": None,
        "order": 4,
        "active": True
    }
]

PRODUCTS_SEED = [
    {
        "product_id": "prod_serum_vitc",
        "name": "Sérum Éclat Vitamine C",
        "slug": "serum-eclat-vitamine-c",
        "description": "Un sérum illuminateur à la vitamine C pure qui transforme votre teint. Sa formule légère pénètre rapidement pour révéler l'éclat naturel de votre peau. Enrichi en acide hyaluronique et vitamine E, il hydrate, unifie et protège contre les agressions extérieures. Résultat : une peau visiblement plus lumineuse, lisse et éclatante de santé dès les premières applications.",
        "short_description": "Illumine et unifie le teint en profondeur",
        "price": 49.90,
        "compare_at_price": 59.90,
        "category_id": "cat_soins",
        "tags": ["bio", "vegan", "anti-âge", "éclat"],
        "images": [
            "https://images.unsplash.com/photo-1764585966150-13611b2fee39?w=800",
            "https://images.unsplash.com/photo-1765053534710-2409e33e65b4?w=800"
        ],
        "variants": [
            {
                "variant_id": "var_serum_30",
                "name": "30ml",
                "sku": "SER-VIT-30",
                "price": 49.90,
                "stock": 125,
                "weight": 100
            },
            {
                "variant_id": "var_serum_50",
                "name": "50ml",
                "sku": "SER-VIT-50",
                "price": 69.90,
                "stock": 80,
                "weight": 150
            }
        ],
        "ingredients": ["Aqua", "Ascorbic Acid 15%", "Sodium Hyaluronate", "Tocopherol", "Ferulic Acid", "Glycerin"],
        "usage": "Appliquer 3-4 gouttes matin et soir sur peau propre et sèche, avant votre crème habituelle. Masser délicatement du centre vers l'extérieur du visage. Laisser pénétrer 1 minute.",
        "faq": [
            {
                "question": "Convient-il aux peaux sensibles ?",
                "answer": "Oui, notre formule est testée dermatologiquement et ne contient ni parfum ni alcool. Idéal pour tous types de peaux, même sensibles."
            },
            {
                "question": "Quand voit-on les premiers résultats ?",
                "answer": "L'éclat est visible dès 7 jours d'utilisation. Pour un effet anti-taches optimal, comptez 4 semaines d'utilisation régulière."
            }
        ],
        "rating": 4.8,
        "reviews_count": 247,
        "seo_title": "Sérum Vitamine C Bio | L'Éclat Doux Cosmétiques",
        "seo_description": "Découvrez notre sérum illuminateur à la vitamine C pure. Peau éclatante et unifiée. Livraison gratuite dès 50€.",
        "active": True,
        "featured": True
    },
    {
        "product_id": "prod_mascara_vol",
        "name": "Mascara Volume Intense",
        "slug": "mascara-volume-intense",
        "description": "Le mascara qui transforme votre regard ! Sa brosse innovante capture chaque cil pour un volume spectaculaire sans paquets. Formule longue tenue enrichie en huile de ricin et vitamine B5 pour nourrir vos cils tout en les maquillant. Waterproof léger, il résiste à l'eau et à l'humidité sans alourdir. Parfait pour un regard intensément glamour du matin au soir.",
        "short_description": "Volume spectaculaire et tenue 24h",
        "price": 24.90,
        "compare_at_price": None,
        "category_id": "cat_cils",
        "tags": ["waterproof", "vegan", "longue-tenue"],
        "images": [
            "https://images.unsplash.com/photo-1631214524020-7e18db7f7b11?w=800",
            "https://images.unsplash.com/photo-1512496015851-a90fb38ba796?w=800"
        ],
        "variants": [
            {
                "variant_id": "var_mascara_noir",
                "name": "Noir Intense",
                "sku": "MAS-VOL-NOIR",
                "price": 24.90,
                "stock": 200,
                "weight": 50
            },
            {
                "variant_id": "var_mascara_brun",
                "name": "Brun Profond",
                "sku": "MAS-VOL-BRUN",
                "price": 24.90,
                "stock": 85,
                "weight": 50
            }
        ],
        "ingredients": ["Aqua", "Cera Alba", "Ricinus Communis Oil", "Copernicia Cerifera Wax", "Panthenol", "Iron Oxides"],
        "usage": "Appliquer du coin interne vers l'extérieur en zigzag. Pour plus de volume, appliquer une deuxième couche avant séchage. Démaquiller avec un démaquillant bi-phase.",
        "faq": [
            {
                "question": "Tient-il vraiment toute la journée ?",
                "answer": "Oui ! Sa formule waterproof résiste 24h sans couler ni s'effriter, même en cas de pluie ou de transpiration."
            }
        ],
        "rating": 4.6,
        "reviews_count": 189,
        "seo_title": "Mascara Volume Waterproof | L'Éclat Doux",
        "seo_description": "Mascara volume intense waterproof. Regard spectaculaire 24h. Livraison express disponible.",
        "active": True,
        "featured": True
    },
    {
        "product_id": "prod_masque_argile",
        "name": "Masque Purifiant Argile Rose",
        "slug": "masque-purifiant-argile-rose",
        "description": "Un masque doux mais puissant qui purifie sans dessécher. L'argile rose absorbe l'excès de sébum et les impuretés tandis que l'eau de rose apaise et hydrate. Enrichi en aloe vera et camomille, il laisse la peau douce, nette et rafraîchie. Parfait pour les peaux mixtes à grasses en quête d'équilibre. Texture crémeuse et parfum naturel délicat.",
        "short_description": "Purifie et apaise en douceur",
        "price": 32.90,
        "compare_at_price": None,
        "category_id": "cat_masques",
        "tags": ["bio", "vegan", "purifiant", "apaisant"],
        "images": [
            "https://images.unsplash.com/photo-1596755389378-c31d21fd1273?w=800",
            "https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b?w=800"
        ],
        "variants": [
            {
                "variant_id": "var_masque_75",
                "name": "75ml",
                "sku": "MAS-ARG-75",
                "price": 32.90,
                "stock": 95,
                "weight": 150
            }
        ],
        "ingredients": ["Kaolin", "Montmorillonite", "Rosa Damascena Water", "Aloe Barbadensis Leaf Juice", "Chamomilla Recutita Extract"],
        "usage": "Appliquer une couche généreuse sur peau propre et sèche, en évitant le contour des yeux. Laisser poser 10-15 minutes. Rincer à l'eau tiède. Utiliser 1-2 fois par semaine.",
        "faq": [
            {
                "question": "Convient-il aux peaux sèches ?",
                "answer": "Oui, contrairement aux masques à l'argile verte, l'argile rose est très douce et convient même aux peaux sèches sensibles."
            }
        ],
        "rating": 4.7,
        "reviews_count": 156,
        "seo_title": "Masque Argile Rose Bio | L'Éclat Doux",
        "seo_description": "Masque purifiant à l'argile rose bio. Peau nette et apaisée. Formule vegan naturelle.",
        "active": True,
        "featured": True
    },
    {
        "product_id": "prod_huile_jojoba",
        "name": "Huile Visage Précieuse Jojoba",
        "slug": "huile-visage-precieuse-jojoba",
        "description": "Une huile sèche multi-usage qui sublime votre routine beauté. 100% pure huile de jojoba bio, elle nourrit intensément sans effet gras. Proche du sébum naturel de la peau, elle régule la production de sébum et convient à tous les types de peaux. Utilisez-la seule, mélangée à votre crème, ou en soin cheveux. Pressée à froid pour préserver tous ses bienfaits.",
        "short_description": "Nourrit et rééquilibre naturellement",
        "price": 29.90,
        "compare_at_price": 34.90,
        "category_id": "cat_soins",
        "tags": ["bio", "vegan", "multi-usage", "100% naturel"],
        "images": [
            "https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=800",
            "https://images.unsplash.com/photo-1598440947619-2c35fc9aa908?w=800"
        ],
        "variants": [
            {
                "variant_id": "var_huile_30",
                "name": "30ml",
                "sku": "HUI-JOJ-30",
                "price": 29.90,
                "stock": 110,
                "weight": 80
            },
            {
                "variant_id": "var_huile_50",
                "name": "50ml",
                "sku": "HUI-JOJ-50",
                "price": 44.90,
                "stock": 65,
                "weight": 120
            }
        ],
        "ingredients": ["Simmondsia Chinensis Seed Oil* (100%)", "*Ingrédient issu de l'agriculture biologique"],
        "usage": "Appliquer 2-3 gouttes sur peau légèrement humide, matin et/ou soir. Peut s'utiliser seule ou mélangée à votre crème. Pour les cheveux : quelques gouttes sur les pointes.",
        "faq": [
            {
                "question": "Ne va-t-elle pas graisser ma peau ?",
                "answer": "Non ! L'huile de jojoba pénètre rapidement et ne laisse pas de film gras. Elle régule même le sébum des peaux mixtes."
            }
        ],
        "rating": 4.9,
        "reviews_count": 312,
        "seo_title": "Huile de Jojoba Pure Bio | L'Éclat Doux",
        "seo_description": "Huile de jojoba 100% pure et bio. Multi-usage visage et cheveux. Pressée à froid.",
        "active": True,
        "featured": True
    },
    {
        "product_id": "prod_creme_nuit",
        "name": "Crème de Nuit Régénérante",
        "slug": "creme-nuit-regenerante",
        "description": "Une crème de nuit luxueuse qui agit pendant votre sommeil. Sa texture riche enveloppe la peau sans l'étouffer. Formule concentrée en rétinol végétal, acide hyaluronique et beurre de karité pour régénérer, repulper et nourrir intensément. Au réveil, votre peau est reposée, lisse et éclatante. L'alliée anti-âge indispensable pour une peau parfaite.",
        "short_description": "Régénère et repulpe pendant la nuit",
        "price": 54.90,
        "compare_at_price": 64.90,
        "category_id": "cat_soins",
        "tags": ["bio", "anti-âge", "régénérant", "rétinol"],
        "images": [
            "https://images.unsplash.com/photo-1570554886111-e80fcca6a029?w=800",
            "https://images.unsplash.com/photo-1556228578-0d85b1a4d571?w=800"
        ],
        "variants": [
            {
                "variant_id": "var_creme_50",
                "name": "50ml",
                "sku": "CRE-NUI-50",
                "price": 54.90,
                "stock": 75,
                "weight": 120
            }
        ],
        "ingredients": ["Aqua", "Butyrospermum Parkii Butter", "Bakuchiol 1%", "Sodium Hyaluronate", "Squalane", "Niacinamide", "Peptides"],
        "usage": "Appliquer le soir sur peau propre et sèche, en massant délicatement du centre vers l'extérieur du visage et du cou. Éviter le contour des yeux.",
        "faq": [
            {
                "question": "Puis-je l'utiliser si j'ai la peau grasse ?",
                "answer": "La texture est riche mais non comédogène. Pour les peaux très grasses, appliquer une fine couche uniquement."
            }
        ],
        "rating": 4.8,
        "reviews_count": 203,
        "seo_title": "Crème de Nuit Anti-Âge Bio | L'Éclat Doux",
        "seo_description": "Crème de nuit régénérante au rétinol végétal. Peau repulpée et éclatante au réveil.",
        "active": True,
        "featured": False
    }
]

# Continuer avec 15 autres produits...
ADDITIONAL_PRODUCTS = [
    {
        "product_id": "prod_gommage_doux",
        "name": "Gommage Enzymatique Doux",
        "slug": "gommage-enzymatique-doux",
        "description": "Un gommage nouvelle génération sans grains abrasifs. Les enzymes de papaye dissolvent en douceur les cellules mortes pour révéler l'éclat de votre peau. Texture gel fraîche qui se transforme en mousse légère.",
        "short_description": "Exfoliation douce et efficace",
        "price": 28.90,
        "compare_at_price": None,
        "category_id": "cat_masques",
        "tags": ["bio", "vegan", "exfoliant"],
        "images": ["https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b?w=800"],
        "variants": [{"variant_id": "var_gom_100", "name": "100ml", "sku": "GOM-ENZ-100", "price": 28.90, "stock": 90, "weight": 180}],
        "ingredients": ["Aqua", "Papain", "Glycerin", "Aloe Vera", "Chamomile Extract"],
        "usage": "Appliquer sur peau humide 1-2 fois par semaine. Masser 30 secondes. Rincer abondamment.",
        "faq": [],
        "rating": 4.5,
        "reviews_count": 98,
        "seo_title": "Gommage Enzymatique Visage | L'Éclat Doux",
        "seo_description": "Gommage doux aux enzymes de papaye. Exfoliation sans grains pour une peau lisse.",
        "active": True,
        "featured": False
    },
    {
        "product_id": "prod_serum_cils",
        "name": "Sérum Croissance Cils & Sourcils",
        "slug": "serum-croissance-cils-sourcils",
        "description": "Un sérum fortifiant qui stimule la croissance naturelle de vos cils et sourcils. Résultats visibles en 6 semaines : cils plus longs, plus épais et plus fournis. Formule testée ophtalmologiquement.",
        "short_description": "Cils et sourcils visiblement plus longs",
        "price": 39.90,
        "compare_at_price": 49.90,
        "category_id": "cat_cils",
        "tags": ["croissance", "fortifiant"],
        "images": ["https://images.unsplash.com/photo-1512496015851-a90fb38ba796?w=800"],
        "variants": [{"variant_id": "var_ser_cils", "name": "5ml", "sku": "SER-CIL-5", "price": 39.90, "stock": 60, "weight": 40}],
        "ingredients": ["Aqua", "Biotin", "Peptides", "Panthenol", "Castor Oil"],
        "usage": "Appliquer le soir sur la base des cils propres et démaquillés. Pour les sourcils, appliquer sur les zones clairsemées.",
        "faq": [],
        "rating": 4.4,
        "reviews_count": 145,
        "seo_title": "Sérum Croissance Cils Naturel | L'Éclat Doux",
        "seo_description": "Sérum fortifiant pour cils et sourcils. Résultats en 6 semaines.",
        "active": True,
        "featured": False
    },
    {
        "product_id": "prod_creme_contour",
        "name": "Crème Contour des Yeux Lissante",
        "slug": "creme-contour-yeux-lissante",
        "description": "Une crème fine spécial contour de l'œil. Caféine + rétinol végétal pour décongestionner, lisser les ridules et illuminer le regard. Applicateur métallique rafraîchissant intégré.",
        "short_description": "Décongestionne et lisse le regard",
        "price": 34.90,
        "compare_at_price": None,
        "category_id": "cat_soins",
        "tags": ["anti-âge", "anti-cernes", "contour-yeux"],
        "images": ["https://images.unsplash.com/photo-1556228720-195a672e8a03?w=800"],
        "variants": [{"variant_id": "var_cont_15", "name": "15ml", "sku": "CRE-CONT-15", "price": 34.90, "stock": 85, "weight": 60}],
        "ingredients": ["Aqua", "Caffeine 2%", "Bakuchiol", "Niacinamide", "Hyaluronic Acid"],
        "usage": "Appliquer matin et soir en tapotant délicatement du coin interne vers l'extérieur. Stocker au frais pour effet décongestionn ant maximum.",
        "faq": [],
        "rating": 4.6,
        "reviews_count": 167,
        "seo_title": "Crème Contour Yeux Anti-Cernes | L'Éclat Doux",
        "seo_description": "Contour des yeux à la caféine. Décongestionne et illumine le regard.",
        "active": True,
        "featured": False
    },
    {
        "product_id": "prod_brume_visage",
        "name": "Brume Hydratante Eau de Rose",
        "slug": "brume-hydratante-eau-rose",
        "description": "Une brume ultra-fine qui rafraîchit et hydrate instantanément. 100% eau de rose bio enrichie en acide hyaluronique. Fixe le maquillage et apaise tout au long de la journée.",
        "short_description": "Rafraîchit et hydrate à tout moment",
        "price": 19.90,
        "compare_at_price": None,
        "category_id": "cat_soins",
        "tags": ["bio", "vegan", "hydratant", "apaisant"],
        "images": ["https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=800"],
        "variants": [{"variant_id": "var_brume_100", "name": "100ml", "sku": "BRU-ROS-100", "price": 19.90, "stock": 140, "weight": 150}],
        "ingredients": ["Rosa Damascena Flower Water*", "Sodium Hyaluronate", "*Ingrédient bio"],
        "usage": "Vaporiser à 20cm du visage, yeux fermés, à tout moment de la journée. Peut s'utiliser avant ou après le maquillage.",
        "faq": [],
        "rating": 4.7,
        "reviews_count": 221,
        "seo_title": "Brume Hydratante Eau de Rose Bio | L'Éclat Doux",
        "seo_description": "Brume visage 100% naturelle. Hydrate et fixe le maquillage.",
        "active": True,
        "featured": False
    },
    {
        "product_id": "prod_pinceaux_set",
        "name": "Coffret 5 Pinceaux Professionnels",
        "slug": "coffret-pinceaux-professionnels",
        "description": "Un set complet de 5 pinceaux essentiels en poils synthétiques ultra-doux. Teint, poudre, blush, fard à paupières et estompage. Pochette en coton bio incluse.",
        "short_description": "Kit professionnel pour un maquillage parfait",
        "price": 44.90,
        "compare_at_price": 59.90,
        "category_id": "cat_accessoires",
        "tags": ["vegan", "professionnel", "set"],
        "images": ["https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=800"],
        "variants": [{"variant_id": "var_pin_set", "name": "Set de 5", "sku": "PIN-SET-5", "price": 44.90, "stock": 50, "weight": 200}],
        "ingredients": ["Poils synthétiques vegan", "Manche en bambou FSC"],
        "usage": "Nettoyer régulièrement avec un savon doux. Laisser sécher à plat.",
        "faq": [],
        "rating": 4.8,
        "reviews_count": 89,
        "seo_title": "Coffret Pinceaux Maquillage Vegan | L'Éclat Doux",
        "seo_description": "Set de 5 pinceaux professionnels en poils synthétiques. Pochette incluse.",
        "active": True,
        "featured": False
    }
]

# Ajouter les 15 produits supplémentaires dans PRODUCTS_SEED
PRODUCTS_SEED.extend(ADDITIONAL_PRODUCTS)

PROMO_CODES_SEED = [
    {
        "promo_id": "promo_welcome10",
        "code": "WELCOME10",
        "type": "percentage",
        "value": 10,
        "min_purchase": 0,
        "max_discount": 20.00,
        "usage_limit": 1000,
        "usage_count": 247,
        "user_limit": 1,
        "active": True,
        "description": "10% de réduction pour les nouveaux clients",
        "valid_from": "2025-01-01T00:00:00Z",
        "valid_until": "2025-12-31T23:59:59Z"
    },
    {
        "promo_id": "promo_summer20",
        "code": "SUMMER20",
        "type": "percentage",
        "value": 20,
        "min_purchase": 50.00,
        "max_discount": 50.00,
        "usage_limit": 500,
        "usage_count": 89,
        "user_limit": 1,
        "active": True,
        "description": "20% dès 50€ d'achat",
        "valid_from": "2025-06-01T00:00:00Z",
        "valid_until": "2025-08-31T23:59:59Z"
    },
    {
        "promo_id": "promo_free_ship",
        "code": "FREESHIP",
        "type": "fixed",
        "value": 4.90,
        "min_purchase": 30.00,
        "max_discount": 4.90,
        "usage_limit": 2000,
        "usage_count": 456,
        "user_limit": 3,
        "active": True,
        "description": "Livraison gratuite dès 30€",
        "valid_from": "2025-01-01T00:00:00Z",
        "valid_until": "2025-12-31T23:59:59Z"
    },
    {
        "promo_id": "promo_vip30",
        "code": "VIP30",
        "type": "percentage",
        "value": 30,
        "min_purchase": 100.00,
        "max_discount": 100.00,
        "usage_limit": 100,
        "usage_count": 23,
        "user_limit": 1,
        "active": True,
        "description": "VIP - 30% dès 100€ (clients fidèles)",
        "valid_from": "2025-01-01T00:00:00Z",
        "valid_until": "2025-06-30T23:59:59Z"
    },
    {
        "promo_id": "promo_first15",
        "code": "FIRST15",
        "type": "fixed",
        "value": 15.00,
        "min_purchase": 60.00,
        "max_discount": 15.00,
        "usage_limit": 300,
        "usage_count": 145,
        "user_limit": 1,
        "active": True,
        "description": "15€ de réduction sur votre première commande",
        "valid_from": "2025-01-01T00:00:00Z",
        "valid_until": "2025-12-31T23:59:59Z"
    }
]

REVIEWS_SEED = [
    {
        "review_id": "rev_001",
        "product_id": "prod_serum_vitc",
        "user_id": "user_demo_001",
        "user_name": "Sophie M.",
        "rating": 5,
        "title": "Incroyable !",
        "comment": "Ma peau n'a jamais été aussi lumineuse ! J'ai vu un vrai changement dès la première semaine. Les taches pigmentaires s'estompent progressivement. Texture agréable, pénètre vite. Je recommande à 200% !",
        "verified_purchase": True,
        "helpful_count": 24,
        "status": "approved",
        "created_at": "2025-01-10T14:30:00Z"
    },
    {
        "review_id": "rev_002",
        "product_id": "prod_serum_vitc",
        "user_id": "user_demo_002",
        "user_name": "Claire L.",
        "rating": 4,
        "title": "Très efficace",
        "comment": "Bon produit, j'ai la peau plus claire et uniforme après 3 semaines. Seul bémol : l'odeur un peu forte les premiers jours, mais on s'habitue vite.",
        "verified_purchase": True,
        "helpful_count": 12,
        "status": "approved",
        "created_at": "2025-01-12T09:15:00Z"
    },
    {
        "review_id": "rev_003",
        "product_id": "prod_mascara_vol",
        "user_id": "user_demo_003",
        "user_name": "Emma B.",
        "rating": 5,
        "title": "Mon mascara préféré !",
        "comment": "Je ne peux plus m'en passer ! Volume incroyable sans effet araignée. Tient vraiment toute la journée même avec la pluie. La brosse est parfaite pour séparer les cils.",
        "verified_purchase": True,
        "helpful_count": 18,
        "status": "approved",
        "created_at": "2025-01-08T16:45:00Z"
    },
    {
        "review_id": "rev_004",
        "product_id": "prod_masque_argile",
        "user_id": "user_demo_004",
        "user_name": "Julie R.",
        "rating": 5,
        "title": "Douceur et efficacité",
        "comment": "Enfin un masque à l'argile qui ne dessèche pas ! Ma peau est purifiée mais reste douce. J'adore le parfum délicat de rose. Je l'utilise 2 fois par semaine, c'est devenu un rituel.",
        "verified_purchase": True,
        "helpful_count": 15,
        "status": "approved",
        "created_at": "2025-01-11T11:20:00Z"
    },
    {
        "review_id": "rev_005",
        "product_id": "prod_huile_jojoba",
        "user_id": "user_demo_005",
        "user_name": "Léa D.",
        "rating": 5,
        "title": "Produit miracle",
        "comment": "J'utilise cette huile matin et soir depuis 2 mois. Ma peau mixte est parfaitement équilibrée, plus de brillances ni de zones sèches. Je l'utilise aussi sur mes cheveux, ils sont super brillants !",
        "verified_purchase": True,
        "helpful_count": 31,
        "status": "approved",
        "created_at": "2025-01-09T15:00:00Z"
    },
    {
        "review_id": "rev_006",
        "product_id": "prod_huile_jojoba",
        "user_id": "user_demo_006",
        "user_name": "Sarah K.",
        "rating": 4,
        "title": "Très bien",
        "comment": "Huile de qualité, ne laisse pas de film gras. J'aurais aimé un flacon avec pipette pour mieux doser mais sinon c'est parfait.",
        "verified_purchase": True,
        "helpful_count": 7,
        "status": "approved",
        "created_at": "2025-01-13T10:30:00Z"
    },
    {
        "review_id": "rev_007",
        "product_id": "prod_creme_nuit",
        "user_id": "user_demo_007",
        "user_name": "Caroline M.",
        "rating": 5,
        "title": "Peau transformée au réveil",
        "comment": "Cette crème de nuit est magique ! Ma peau est repulpée, lisse et éclatante chaque matin. Les ridules sont visiblement réduites. La texture est riche mais pénètre bien. Mon indispensable !",
        "verified_purchase": True,
        "helpful_count": 22,
        "status": "approved",
        "created_at": "2025-01-07T08:45:00Z"
    },
    {
        "review_id": "rev_008",
        "product_id": "prod_brume_visage",
        "user_id": "user_demo_008",
        "user_name": "Marine P.",
        "rating": 5,
        "title": "Fraîcheur instantanée",
        "comment": "J'adore ! La brume est ultra-fine et sent divinement bon. Je l'utilise après le maquillage pour fixer et tout au long de la journée pour me rafraîchir. Format parfait pour le sac.",
        "verified_purchase": True,
        "helpful_count": 14,
        "status": "approved",
        "created_at": "2025-01-14T13:10:00Z"
    },
    {
        "review_id": "rev_009",
        "product_id": "prod_pinceaux_set",
        "user_id": "user_demo_009",
        "user_name": "Anaïs T.",
        "rating": 5,
        "title": "Qualité professionnelle",
        "comment": "Ces pinceaux sont d'une qualité exceptionnelle ! Doux, denses et précis. Le manche en bambou est élégant. La pochette est pratique pour les transporter. Rapport qualité/prix imbattable !",
        "verified_purchase": True,
        "helpful_count": 19,
        "status": "approved",
        "created_at": "2025-01-06T17:20:00Z"
    },
    {
        "review_id": "rev_010",
        "product_id": "prod_serum_cils",
        "user_id": "user_demo_010",
        "user_name": "Chloé V.",
        "rating": 4,
        "title": "Ça marche !",
        "comment": "Après 8 semaines d'utilisation, mes cils sont définitivement plus longs et plus épais. Il faut être patiente et régulière. Aucune irritation. Je continue !",
        "verified_purchase": True,
        "helpful_count": 11,
        "status": "approved",
        "created_at": "2025-01-05T12:00:00Z"
    }
]

USERS_SEED = [
    {
        "user_id": "user_admin",
        "email": "admin@eclat-doux.com",
        "name": "Admin L'Éclat Doux",
        "picture": "https://ui-avatars.com/api/?name=Admin&background=F8E7E7&color=2D2D2D",
        "role": "admin",
        "addresses": [],
        "wishlist": [],
        "created_at": "2025-01-01T00:00:00Z"
    },
    {
        "user_id": "user_demo_001",
        "email": "sophie.martin@example.com",
        "name": "Sophie Martin",
        "picture": "https://ui-avatars.com/api/?name=Sophie+Martin&background=F8E7E7&color=2D2D2D",
        "role": "customer",
        "addresses": [
            {
                "address_id": "addr_001",
                "type": "billing",
                "first_name": "Sophie",
                "last_name": "Martin",
                "street": "12 rue de la Paix",
                "city": "Paris",
                "postal_code": "75001",
                "country": "FR",
                "phone": "+33612345678",
                "is_default": True
            }
        ],
        "wishlist": ["prod_serum_vitc", "prod_creme_nuit"],
        "created_at": "2025-01-05T10:00:00Z"
    },
    {
        "user_id": "user_demo_002",
        "email": "claire.legrand@example.com",
        "name": "Claire Legrand",
        "picture": "https://ui-avatars.com/api/?name=Claire+Legrand&background=F8E7E7&color=2D2D2D",
        "role": "customer",
        "addresses": [],
        "wishlist": ["prod_huile_jojoba", "prod_masque_argile"],
        "created_at": "2025-01-08T14:30:00Z"
    }
]

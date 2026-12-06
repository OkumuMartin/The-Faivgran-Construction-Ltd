"""Shared content for the site build: photos, services, FAQs, blog posts.

Edit this file, then run:  python tools/images.py  (only when photos change)
                           python tools/build.py   (regenerates all pages)
"""

SITE = "https://www.thefaivgran.com"
NAME = "The Faiv Gran Construction Ltd"
PHONE = "+254713955456"
PHONE_DISPLAY = "+254 713 955 456"
WA = "https://wa.me/254713955456?text=Hello%20The%20Faiv%20Gran%20Construction%2C%20I%27d%20like%20a%20free%20site%20visit%20and%20quote."
TAGLINE = "Transforming spaces, transforming lives"

# Category keys used by the gallery filter
CATS = {
    "structure": "Structural & Civil",
    "roofing": "Roofing & Steel",
    "interiors": "Interiors & Joinery",
    "commercial": "Commercial Fit-outs",
}

# (gallery number, file slug, alt text, category, optional project caption)
GALLERY = [
    (1, "church-steel-roof-trusses", "Light-gauge steel roof trusses going up on a church building", "roofing", None),
    (2, "church-arched-gables", "Church building with pointed-arch gables and finished blockwork", "structure", None),
    (3, "fitted-kitchen-island", "Modern fitted kitchen with central island, white cabinetry and timber accents", "interiors", None),
    (4, "passage-floor-works", "Narrow residential passage with new floor finish and drainage", "structure", None),
    (5, "passage-screed-works", "Workers laying floor screed in a residential passage", "structure", None),
    (6, "steel-pergola-polycarbonate", "Steel pergola with translucent polycarbonate roofing", "roofing", None),
    (7, "gypsum-ceiling-cove-lighting", "Gypsum ceiling with LED cove lighting and a built-in TV wall unit being finished", "interiors", None),
    (8, "acoustic-ceiling-led-panels", "Suspended acoustic ceiling tiles with recessed LED panel lights", "interiors", None),
    (9, "kitchen-cabinets-karen", "Fitted kitchen with white base cabinets and timber shelving in Karen, Nairobi", "interiors", "Kitchen cabinet and wardrobe fitting – Karen"),
    (10, "fitted-wardrobe-grey", "Floor-to-ceiling fitted wardrobe with matt grey doors", "interiors", None),
    (11, "slab-reinforcement", "Steel reinforcement laid for a suspended concrete slab", "structure", None),
    (12, "steel-fixers-slab", "Steel fixers tying reinforcement for a concrete slab", "structure", None),
    (13, "engineer-slab-inspection", "Site engineer inspecting slab reinforcement before concreting", "structure", None),
    (14, "church-washrooms-ngara", "Design render of the washroom block at St Francis of Assisi Catholic Church, Ngara", "structure", "Washrooms – St Francis of Assisi Catholic Church, Ngara"),
    (15, "drainage-channel-formwork", "Formwork for a concrete drainage channel beside a warehouse wall", "commercial", None),
    (16, "warehouse-floor-preparation", "Warehouse floor preparation along an external wall", "commercial", None),
    (17, "warehouse-drainage-channel", "Finished concrete drainage channel inside a warehouse", "commercial", None),
    (18, "warehouse-slab-team", "Construction team setting formwork for a warehouse floor slab", "commercial", None),
    (19, "warehouse-slab-pour", "Freshly poured concrete floor slab in a warehouse", "commercial", None),
    (20, "warehouse-floor-complete", "Large warehouse interior with completed floor works", "commercial", None),
    (21, "warehouse-scaffold-install", "Installer working from scaffolding during a warehouse renovation", "commercial", None),
    (22, "warehouse-scaffolding", "Team erecting steel scaffolding inside a warehouse", "commercial", None),
    (23, "warehouse-partition-demolition", "Demolition and new partition works inside a warehouse", "commercial", None),
    (24, "warehouse-mezzanine-offices", "Mezzanine offices taking shape inside a warehouse", "commercial", None),
    (25, "mezzanine-office-construction", "Mezzanine office construction with scaffolding and safety gear", "commercial", None),
    (26, "glass-partitions-assembly", "Aluminium-framed glass office partitions being assembled", "commercial", None),
    (27, "glass-partitions-complete", "Completed aluminium and glass office partitions in a warehouse", "commercial", None),
    (28, "warehouse-floor-rehabilitation", "Warehouse floor rehabilitation in progress", "commercial", None),
    (29, "built-in-wardrobes-oak", "Built-in wardrobes with oak-finish interiors over a herringbone floor", "interiors", None),
    (30, "carpenter-fitting-wardrobe", "Carpenter fitting a white built-in wardrobe", "interiors", None),
    (31, "shaker-wardrobe-niche", "White shaker-style built-in wardrobe with a display niche", "interiors", None),
    (32, "washroom-tiling-ngong", "Wall tiling in progress during renovation works in Ngong", "interiors", "Renovation works – Ngong"),
    (33, "marble-effect-wall-tiles", "Marble-effect wall tiles being installed in a washroom", "interiors", None),
    (34, "corridor-painting-umoja", "Freshly painted corridor with new ceiling boards in Umoja", "interiors", "Acoustic ceiling board and painting – Umoja"),
    (35, "blockwork-under-mezzanine", "Blockwork partition walls built under a steel mezzanine", "commercial", None),
    (36, "storage-shelving-frame", "Built-in shelving framework in a storage room", "interiors", None),
    (37, "kitchenette-timber-cabinets", "Kitchenette with timber-finish base cabinets", "interiors", None),
    (38, "water-pipe-trench", "Excavated trench with a new water supply pipe", "structure", None),
    (39, "school-paving-drainage", "Paving and drainage works beside a school building", "structure", None),
    (40, "apartment-structure-uthiru", "Multi-storey apartment block under construction in Uthiru", "structure", "Structural work (steel fixing) – Uthiru"),
    (41, "concrete-pump-slab-pour", "Concrete pump pouring a reinforced slab on a high-rise site", "structure", None),
    (42, "large-slab-reinforcement", "Reinforcement grid for a large suspended slab", "structure", None),
    (43, "residential-steel-roof-trusses", "Light-gauge steel roof trusses on a residence", "roofing", None),
    (44, "steel-roof-truss-aerial", "Aerial view of steel roof truss installation", "roofing", None),
    (45, "galvanised-roof-framing", "Galvanised steel roof framing over a residential building", "roofing", None),
    (46, "steel-trusses-masonry", "Galvanised steel roof trusses installed over masonry walls", "roofing", None),
    (47, "steel-truss-framework", "Steel roof truss framework seen from the top", "roofing", None),
    (48, "steel-trusses-purlins", "Steel roof trusses with purlins fixed in place", "roofing", None),
    (49, "truss-underside-ceiling", "Underside of a steel roof truss with ceiling boards", "roofing", None),
    (50, "steel-security-door", "Custom steel security door with a decorative side panel", "roofing", None),
    (51, "steel-door-fabrication", "Steel door being fabricated in the workshop", "roofing", None),
    (52, "roofing-loresho-apartment", "Steel roof structure and insulation at Loresho Apartment", "roofing", "Roofing and mild steel work – Loresho Apartment"),
    (53, "stainless-balustrades", "Stainless steel balcony balustrades on an apartment block", "roofing", None),
    (54, "steel-double-door-install", "Installing a decorative steel double door", "roofing", None),
    (55, "steel-double-door-complete", "Completed decorative steel double door", "roofing", None),
    (56, "steel-gate-panels", "Fabricated steel gate panels with a chevron pattern", "roofing", None),
    (57, "apartment-blocks-site", "Apartment blocks under construction with the site team", "structure", None),
    (58, "residential-slab-reinforcement", "Slab reinforcement on a residential building", "structure", None),
    (59, "staircase-formwork", "Staircase formwork and reinforcement before concreting", "structure", None),
    (60, "engineer-on-slab", "Site engineer standing on slab reinforcement", "structure", None),
    (61, "gypsum-ceiling-parklands", "Gypsum ceiling with LED cove lighting at Hilal Residence, Parklands", "interiors", "Gypsum ceiling at Hilal Residence – Parklands"),
    (62, "gypsum-ceiling-chandelier", "Gypsum ceiling with coloured LED lighting and a chandelier", "interiors", None),
    (63, "drainage-inspection-chamber", "New drainage line and inspection chamber", "structure", None),
]

# Other photos: source file in the original upload -> slug
EXTRA = {
    "welcome img.jpg": "faivgran-site-engineer",
    "background.jpg": "column-formwork",
    "construction-trends.jpg": "blog-construction-trends",
    "right-contractor.jpg": "blog-right-contractor",
    "building-techniques.jpg": "blog-sustainable-building",
    "safety-practices.jpg": "blog-site-safety",
    "construction-permit.jpg": "blog-permits",
    "construction-budget.jpg": "blog-budgeting",
    "construction-materials.jpg": "blog-materials",
    "construction-technology.jpg": "blog-technology",
    "construction-management.jpg": "blog-maintenance",
}

def g(n):
    """Slug for gallery photo number n."""
    for row in GALLERY:
        if row[0] == n:
            return f"g{n:02d}-{row[1]}"
    raise KeyError(n)

def galt(n):
    return next(r[2] for r in GALLERY if r[0] == n)

HERO = g(3)

SERVICES = [
    dict(slug="site-analysis", title="Site Analysis & Planning", short="Detailed site surveys and strategic planning for optimal construction.",
         long="Before anything is built we study the ground, access, drainage and approvals. You get a clear plan, realistic costing and a programme you can rely on.",
         items=["Site visits & surveys", "Feasibility & costing", "Approvals guidance"], img=13, icon="pin"),
    dict(slug="project-management", title="Project Management", short="Efficient scheduling, execution and delivery of projects through MS Project.",
         long="One accountable team runs your project end to end. We schedule every trade in MS Project, track progress on site and keep you updated at each milestone.",
         items=["MS Project scheduling", "Site supervision", "Progress reporting"], img=18, icon="list"),
    dict(slug="interior-exterior-design", title="Interior & Exterior Design", short="Creative and modern design solutions tailored to your needs.",
         long="From gypsum ceilings with cove lighting to fitted kitchens, wardrobes and finishes, we design and build interiors and facades that feel considered and last.",
         items=["Gypsum & acoustic ceilings", "Kitchens & wardrobes", "Tiling, painting & finishes"], img=62, icon="paint"),
    dict(slug="plumbing", title="Plumbing Works", short="Reliable installation and maintenance of plumbing systems.",
         long="Water supply, drainage and sanitary installations done properly the first time — trenching, pipework, inspection chambers and washroom fit-outs.",
         items=["Water supply lines", "Drainage & chambers", "Washroom fit-outs"], img=63, icon="wrench"),
    dict(slug="roofing", title="Roofing Works", short="Strong and durable roofing solutions for all structures.",
         long="Light-gauge steel trusses, purlins, insulation and roof coverings for homes, churches, apartments and commercial buildings.",
         items=["Steel roof trusses", "Roof covering & insulation", "Pergolas & canopies"], img=45, icon="home"),
    dict(slug="civil-works", title="Civil Works", short="Infrastructure development and heavy-duty construction services.",
         long="Foundations, reinforced concrete slabs, columns and staircases, plus paving and drainage — the structural work everything else depends on.",
         items=["Reinforced concrete", "Slabs, columns & stairs", "Paving & drainage"], img=41, icon="route"),
    dict(slug="electrical", title="Electrical Works", short="Safe and efficient electrical installations and maintenance.",
         long="Wiring, lighting and power installations planned around your space — including LED panel and cove lighting integrated into our ceilings.",
         items=["Wiring & power", "LED & feature lighting", "Maintenance"], img=8, icon="bolt"),
    dict(slug="steel-fabrication", title="Steel Fabrication", short="Custom steel doors, gates, balustrades and mild steel works.",
         long="Made-to-measure steel security doors, gates, balustrades and structural steel, fabricated in our workshop and installed by our own team.",
         items=["Security doors & gates", "Balustrades & rails", "Mild steel structures"], img=55, icon="hammer"),
]

COMMITMENTS = [
    ("Structural integrity & safety first", "Every element is engineered and checked before it is covered up."),
    ("On or ahead of schedule", "Planned in MS Project and tracked on site, week by week."),
    ("Precision engineering & modern standards", "Current methods, quality materials, careful workmanship."),
    ("Transparent pricing, no hidden costs", "A detailed quote up front, and no surprises later."),
    ("Sustainable, environmentally conscious methods", "Less waste, efficient designs, durable materials."),
]

WHY = [
    ("Urban & remote expertise", "We specialise in both urban and remote construction, adapting to every environment."),
    ("Professional team", "Experienced engineers, architects and skilled craftsmen on every project."),
    ("On-time project delivery", "We commit to the agreed timeline without compromising on quality."),
    ("Quality assurance", "High-quality materials and sustainable methods that make buildings last."),
]

PROCESS = [
    ("Free consultation", "Tell us about your project by phone, WhatsApp or our contact form."),
    ("Site visit & assessment", "We visit the site at no cost, take measurements and understand your goals."),
    ("Design & transparent quote", "You receive a clear scope, design direction and an itemised quote."),
    ("Build & manage", "Our team builds while we schedule, supervise and report progress."),
    ("Handover", "A final walkthrough together, with every detail checked and finished."),
]

# Before / after pairs for the comparison slider: (title, subtitle, before photo, after photo)
BEFORE_AFTER = [
    ("Office partitions", "Warehouse mezzanine offices", 26, 27),
    ("Fitted wardrobe", "Built-in shaker wardrobe", 30, 31),
    ("Steel door", "Decorative steel double door", 54, 55),
]

# "Plan your project" brief builder
BRIEF = {
    "type": ("What are you planning?", ["New build", "Renovation", "Interiors & finishes", "Roofing & steel", "Commercial fit-out", "Something else"]),
    "stage": ("What stage are you at?", ["Just an idea", "I have drawings", "Ready to start"]),
    "time": ("When would you like to start?", ["As soon as possible", "In 1–3 months", "In 3–6 months", "I'm flexible"]),
}

# Projects featured on the home page (gallery numbers)
FEATURED = [14, 40, 9, 34, 61, 32, 52]

FAQS = [
    ("Do you offer free site visits and quotes?",
     "Yes. We visit your site at no cost and with no obligation, assess the work and then give you a detailed, itemised quote."),
    ("Which areas do you work in?",
     "We are based in Nairobi and have delivered projects in Karen, Parklands, Loresho, Ngara, Uthiru, Umoja, Ngong and more. We also take on projects in other parts of Kenya, including remote sites."),
    ("What kind of projects do you take on?",
     "Residential homes and apartments, churches, schools, warehouses and offices — from new structures and roofing to renovations, interiors, kitchens, wardrobes and gypsum ceilings."),
    ("How do you price your work?",
     "Transparently. After the site visit you get an itemised quote covering materials and labour, so you know exactly what you are paying for — no hidden costs."),
    ("How do you keep projects on schedule?",
     "We plan every project in MS Project, supervise the site daily and keep you updated at each milestone, so the agreed timeline is met without cutting corners."),
    ("How do I get started?",
     "Call or WhatsApp us on +254 713 955 456, or send a message through our contact page. We will arrange a convenient time for a free site visit."),
]

BLOG = [
    ("blog-construction-trends", "5 Key Trends in Modern Construction", "Trends",
     "Explore the latest construction trends shaping the industry.",
     "Construction is rapidly evolving with new technologies like AI, smart materials and modular construction. These trends improve efficiency, reduce waste and promote sustainability. Other major trends include 3D printing, green construction and automation."),
    ("blog-right-contractor", "How to Choose the Right Contractor", "Guides",
     "The essential factors to consider when hiring a contractor.",
     "When selecting a contractor, check their licensing, experience and past work. Read client reviews, ask for a clear project timeline, and make sure they provide a detailed contract with pricing, warranties and scope of work."),
    ("blog-sustainable-building", "Sustainable Building Techniques", "Sustainability",
     "How eco-friendly materials are changing construction.",
     "Sustainable construction reduces environmental impact by using recycled materials, solar panels, rainwater harvesting and energy-efficient designs. Green roofs and insulated concrete help conserve energy."),
    ("blog-site-safety", "Top Safety Practices for Construction Sites", "Safety",
     "Keep every site safe with these crucial practices.",
     "Construction safety includes wearing protective gear, securing scaffolding, handling equipment properly and following safety training protocols. Regular inspections and clear signage prevent workplace accidents."),
    ("blog-permits", "Understanding Construction Permits & Regulations", "Guides",
     "The legal requirements to know before you start.",
     "Building projects require permits for zoning, structural work, electrical and plumbing installations. Failing to secure the necessary approvals can lead to fines, project delays or legal issues."),
    ("blog-budgeting", "Budgeting for Your Construction Project", "Planning",
     "Cost-saving strategies and budgeting techniques.",
     "A well-planned budget prevents overspending. Always include contingency funds for unexpected costs. Compare contractor estimates, track expenses and prioritise essential work to stay within budget."),
    ("blog-materials", "Choosing the Right Building Materials", "Materials",
     "How to select durable, high-quality materials for your project.",
     "The choice of materials affects the longevity and sustainability of a project. Opt for high-quality, weather-resistant materials like reinforced concrete, steel and treated wood to ensure durability."),
    ("blog-technology", "The Role of Technology in Construction", "Technology",
     "How drones, AI and 3D printing are changing construction.",
     "Technology is transforming construction through AI-powered project management, 3D-printed houses and drone site inspections. These advancements improve efficiency, safety and cost-effectiveness."),
    ("blog-maintenance", "How to Maintain Your Building After Construction", "Maintenance",
     "Essential tips to keep your structure in top condition for years.",
     "Regular inspections, timely repairs and proper waterproofing extend the life of a building. Maintain HVAC systems, repaint surfaces and clean gutters to prevent long-term damage."),
]

"""Insights articles — each becomes its own page (<slug>.html) with BlogPosting schema.

sections: list of (heading, blocks). A block is a paragraph string, or a list of
strings for a bulleted list. "{{RATES}}" inserts the cost table built from
content.ESTIMATOR, so the article and the estimator always agree.
"""

ARTICLES = [
    dict(
        slug="cost-to-build-a-house-in-kenya", img="g57-apartment-blocks-site", cat="Costs",
        title="What Does It Cost to Build a House in Kenya?",
        excerpt="The main cost drivers, indicative price ranges per square metre, and how to get a quote you can rely on.",
        sections=[
            (None, [
                "It is the first question almost every client asks us — and the honest answer is that it depends on a handful of decisions you control. This guide explains what drives the cost of building in Kenya, gives indicative ranges you can use for early planning, and shows how to turn a rough figure into a firm, itemised quote.",
            ]),
            ("The five things that drive your cost", [
                ["<strong>Size.</strong> Cost is usually discussed per square metre of built floor area. Double the floor area and you roughly double the cost.",
                 "<strong>Finish level.</strong> Tiles, sanitary ware, kitchen, doors and ceilings can swing the total more than the structure itself.",
                 "<strong>Design complexity.</strong> Simple rectangular plans are cheaper than many corners, cantilevers, large spans or several roof levels.",
                 "<strong>The site.</strong> Sloping ground, poor access, black cotton soil or rock all add to foundations and logistics.",
                 "<strong>Number of storeys.</strong> Going up saves land but adds structural work, staircases and scaffolding."],
            ]),
            ("Indicative cost per square metre", [
                "The ranges below are indicative figures for planning only. They cover construction (structure, roofing and finishes) but exclude land, professional fees, approvals and furniture. Your actual cost is confirmed after a site visit and full drawings.",
                "{{RATES}}",
                "Use our <a href=\"cost-estimator.html\">cost estimator</a> to apply these ranges to your own floor area in a few seconds.",
            ]),
            ("Costs people forget to budget for", [
                ["Architect, structural engineer and quantity surveyor fees",
                 "County approvals, NCA project registration and, where required, a NEMA environmental assessment",
                 "Water and electricity connections, septic tank or sewer connection",
                 "Boundary wall, gate, driveway and landscaping",
                 "A contingency of around 10% for the unexpected"],
            ]),
            ("How to get a quote you can trust", [
                "A reliable quote is itemised: it lists quantities, materials and labour separately so you can compare like with like. Be cautious of a single lump-sum figure with no breakdown, or a price far below everyone else&rsquo;s — the difference usually reappears later as variations.",
                "We start every project with a free site visit, then give you an itemised quote and a programme. If the budget and the brief do not match, we will tell you early and suggest where to save without compromising the structure.",
            ]),
        ],
    ),
    dict(
        slug="building-approvals-in-nairobi", img="blog-permits", cat="Guides",
        title="Building Approvals in Nairobi: A Step-by-Step Guide",
        excerpt="The approvals you need before you build in Nairobi and Kenya, in the order you need them.",
        sections=[
            (None, [
                "Building without approval can lead to fines, stop orders or even demolition — and it can make a property hard to sell or finance later. The good news is that the process is manageable when you know the steps. Here is how it typically works for a building project in Nairobi; other counties follow a similar path.",
            ]),
            ("1. Get your land documents in order", [
                "You will need a copy of the title deed (or lease), proof that land rates are paid up, and your ID or company documents. If the land is jointly owned or in a family name, sort out consent before anything else.",
            ]),
            ("2. Commission drawings from registered professionals", [
                "Architectural drawings must be prepared by a registered architect, and structural drawings and calculations by a registered engineer. For larger projects a quantity surveyor prepares the bill of quantities, which is also the best basis for comparing contractor quotes.",
            ]),
            ("3. Submit for county planning and building approval", [
                "Drawings are submitted to the county for planning and building approval — in Nairobi this is done through the county&rsquo;s online development permit system. The county checks the design against zoning rules such as land use, plot coverage and building height. Fees depend on the size and value of the project.",
            ]),
            ("4. Environmental approval, where required", [
                "Some projects, especially larger developments, need an environmental impact assessment licence from NEMA before work starts. Your architect or consultant will advise whether yours does.",
            ]),
            ("5. NCA registration", [
                "The National Construction Authority requires the project to be registered and the contractor to be NCA-registered in the right category for the work. Always ask a contractor for their NCA registration before you sign.",
            ]),
            ("6. Inspections and occupation", [
                "During construction the county may inspect the works at key stages. When the building is complete, an occupation certificate confirms it was built as approved — keep it safe, as banks and buyers will ask for it.",
            ]),
            ("How we help", [
                "We guide clients through approvals as part of our site analysis and planning service, and work with your architect and engineer so drawings, approvals and the construction programme line up. Requirements change from time to time and vary by county, so we always confirm the current process for your specific project.",
            ]),
        ],
    ),
    dict(
        slug="steel-vs-timber-roof-trusses", img="g44-steel-roof-truss-aerial", cat="Materials",
        title="Steel vs Timber Roof Trusses: Which Is Right for You?",
        excerpt="An honest comparison of light-gauge steel and timber roof trusses for Kenyan homes and buildings.",
        sections=[
            (None, [
                "The roof structure is one of the biggest decisions in any build. In Kenya the choice is usually between treated timber trusses and galvanised light-gauge steel. We work with both, but most of our recent roofs use steel trusses — here is why, and when timber still makes sense.",
            ]),
            ("Light-gauge steel trusses", [
                ["<strong>No termites, rot or warping.</strong> Galvanised steel does not attract insects or absorb moisture.",
                 "<strong>Accurate and fast.</strong> Members are cut and fabricated precisely, so the roof goes up quickly and sits true.",
                 "<strong>Lighter for the same span.</strong> Less load on your walls and foundations, and wider open spaces are possible.",
                 "<strong>Low maintenance.</strong> No re-treatment needed over the life of the roof."],
            ]),
            ("Timber trusses", [
                ["<strong>Lower material cost</strong> in some cases, particularly for small, simple roofs.",
                 "<strong>Easy to modify on site</strong> by a carpenter.",
                 "<strong>Needs proper treatment</strong> against termites and moisture, and periodic inspection afterwards.",
                 "<strong>Quality varies.</strong> Poorly seasoned timber can twist as it dries, causing a wavy roofline."],
            ]),
            ("Which should you choose?", [
                "For most new homes, apartments, churches and commercial buildings, steel gives better long-term value: it lasts, it stays straight and it costs nothing to maintain. Timber can still suit small extensions or projects where the lowest upfront cost matters most.",
                "Whichever you choose, the details matter — correct spacing, bracing, fixings and insulation. See examples of our <a href=\"gallery.html\">roofing and steel work</a>, or ask us to compare both options for your building at a free site visit.",
            ]),
        ],
    ),
    dict(
        slug="planning-a-home-renovation", img="g32-washroom-tiling-ngong", cat="Planning",
        title="Planning a Home Renovation: Where to Start",
        excerpt="How to plan a renovation that stays on budget — from priorities and scope to living through the works.",
        sections=[
            (None, [
                "A renovation can transform how a home works and feels — or turn into months of stress if it is not planned. These are the steps we walk our clients through before any work starts.",
            ]),
            ("Start with the problem, not the finish", [
                "Write down what is not working today: a dark kitchen, a leaking washroom, not enough storage, a tired ceiling. Fix the things that protect the building first — roof leaks, damp, plumbing and wiring — and then the things that improve daily life.",
            ]),
            ("Set a budget with a contingency", [
                "Decide what you are comfortable spending and keep around 10–15% aside. Renovations uncover surprises — old pipes, weak lintels, hidden damp — far more often than new builds do.",
            ]),
            ("Get the scope down on paper", [
                ["Which rooms, and exactly what changes in each",
                 "Finishes you like: tiles, cabinet colours, ceiling style, lighting",
                 "Anything structural, such as removing a wall, which needs an engineer&rsquo;s input",
                 "When the work must be finished, and any dates that cannot move"],
            ]),
            ("Plan how you will live through it", [
                "Decide whether you will stay at home or move out for the noisiest phases. A good contractor will phase the work so you always have a working washroom and kitchen, protect the rooms you are using, and clean up at the end of every day.",
            ]),
            ("Choose one accountable team", [
                "Renovations involve many trades — masons, plumbers, electricians, carpenters, painters. Having one team coordinate them avoids the classic problem of each trade blaming the other. That is exactly how we work: one plan, one point of contact and an itemised quote. <a href=\"contact.html\">Book a free site visit</a> to get started.",
            ]),
        ],
    ),
    dict(
        slug="how-to-choose-a-contractor-in-kenya", img="blog-right-contractor", cat="Guides",
        title="How to Choose the Right Contractor in Kenya",
        excerpt="Eight checks to make before you hire a contractor — and the warning signs to walk away from.",
        sections=[
            (None, [
                "Your contractor will spend your money, manage your site and decide the quality of a building you will live with for decades. Here is how to choose well.",
            ]),
            ("Eight checks before you sign", [
                ["<strong>NCA registration</strong> in the right category for your project size.",
                 "<strong>Completed projects you can see</strong> — ask for photos, addresses and, if possible, a visit.",
                 "<strong>References</strong> from recent clients with similar projects.",
                 "<strong>An itemised quote</strong>, not a single lump sum.",
                 "<strong>A written programme</strong> showing how long each stage will take.",
                 "<strong>A clear contract</strong> with scope, payment schedule tied to milestones, and how changes are priced.",
                 "<strong>Who supervises the site</strong> day to day, and how you will receive progress updates.",
                 "<strong>Insurance and safety</strong> arrangements for workers and the public."],
            ]),
            ("Warning signs", [
                ["A price far below every other quote",
                 "Large payments demanded upfront before work starts",
                 "Reluctance to put anything in writing",
                 "No completed work they are willing to show you"],
            ]),
            ("Our approach", [
                "We offer free site visits and itemised quotes, plan every project in MS Project and keep you updated at each milestone. Browse <a href=\"gallery.html\">our projects</a> or <a href=\"contact.html\">get in touch</a> — we are happy to answer every question on this list.",
            ]),
        ],
    ),
    dict(
        slug="budgeting-for-your-construction-project", img="blog-budgeting", cat="Planning",
        title="Budgeting for Your Construction Project",
        excerpt="Practical budgeting techniques that keep a build on track — from contingencies to phased payments.",
        sections=[
            (None, [
                "Most projects that run over budget do so because of decisions made — or not made — before construction starts. A realistic budget protects you, your contractor and the quality of the building.",
            ]),
            ("Build the budget from a bill of quantities", [
                "A bill of quantities lists every material and task with measured quantities. It is the most reliable basis for a budget and makes contractor quotes directly comparable. For early planning, our <a href=\"cost-estimator.html\">cost estimator</a> gives an indicative range.",
            ]),
            ("Separate the budget into clear parts", [
                ["Construction: structure, roofing, services and finishes",
                 "Professional fees: architect, engineer, quantity surveyor",
                 "Approvals and connections",
                 "External works: walls, gates, paving, landscaping",
                 "Contingency: around 10% of construction cost"],
            ]),
            ("Pay against milestones, not dates", [
                "Link payments to completed stages — foundations, walling, roof, finishes — so money follows progress. This keeps both sides motivated and makes problems visible early.",
            ]),
            ("Decide finishes early", [
                "Late changes to tiles, kitchens or layouts are the biggest cause of overruns. Choosing finishes before you start lets your quote reflect what you actually want.",
            ]),
            ("Spend where it matters", [
                "Never economise on foundations, structure, waterproofing or the roof — they are expensive to fix later. Finishes can be upgraded over time; the frame cannot.",
            ]),
        ],
    ),
    dict(
        slug="choosing-building-materials", img="blog-materials", cat="Materials",
        title="Choosing the Right Building Materials",
        excerpt="How to select durable materials for Kenyan conditions — from walling and concrete to roofing and finishes.",
        sections=[
            (None, [
                "The materials you choose decide how a building performs in the rain, the sun and the years ahead. Here is what we look at for projects in Kenya.",
            ]),
            ("Walling", [
                "Machine-cut stone remains the most common choice around Nairobi for its strength and availability. Concrete blocks are consistent and fast to lay. Whatever you use, quality mortar, proper bonding and ring beams matter as much as the block itself.",
            ]),
            ("Concrete and reinforcement", [
                "Structural concrete must be mixed to the grade on the engineer&rsquo;s drawings, placed and compacted properly, and cured — kept wet — for several days. Reinforcement should be the specified size and cover, and inspected before every pour.",
            ]),
            ("Roofing", [
                "Galvanised steel trusses with pre-painted steel sheets or tiles give a long-lasting, low-maintenance roof. Add insulation under the covering to keep rooms cooler and quieter when it rains. Our guide to <a href=\"steel-vs-timber-roof-trusses.html\">steel vs timber trusses</a> goes deeper.",
            ]),
            ("Finishes", [
                ["Porcelain tiles for wet areas and high traffic",
                 "Moisture-resistant boards for kitchen and washroom cabinets",
                 "Gypsum ceilings for clean lines and integrated lighting",
                 "Quality paint over properly prepared surfaces"],
            ]),
            ("Buy for the life of the building", [
                "Cheaper materials often cost more within a few years once repairs are counted. We help clients choose materials that balance upfront cost with durability — and we tell you honestly where saving is safe.",
            ]),
        ],
    ),
    dict(
        slug="construction-site-safety", img="blog-site-safety", cat="Safety",
        title="Top Safety Practices for Construction Sites",
        excerpt="The safety practices every well-run site follows — and why they protect clients as well as workers.",
        sections=[
            (None, [
                "A safe site is a well-run site. Accidents hurt people first, but they also stop work, cause delays and create legal risk for the property owner. These are the practices we insist on.",
            ]),
            ("The essentials", [
                ["<strong>Protective equipment</strong> — helmets, boots, gloves, high-visibility vests and harnesses for work at height.",
                 "<strong>Safe scaffolding</strong> — properly erected, braced and inspected, with guard rails and boards.",
                 "<strong>Secure edges and openings</strong> on slabs and stairs.",
                 "<strong>Tidy sites</strong> — clear walkways, materials stacked safely, debris removed daily.",
                 "<strong>Safe electrics</strong> — temporary power protected and equipment in good condition.",
                 "<strong>A secure perimeter</strong> keeping the public and children out."],
            ]),
            ("Training and supervision", [
                "Rules only work when people follow them. Daily supervision by site engineers, short toolbox talks before risky tasks, and the authority to stop unsafe work are what make the difference.",
            ]),
            ("What clients should ask", [
                "Ask any contractor how they manage safety, who is responsible on site and what happens if an accident occurs. Structural integrity and safety come first on every project we deliver.",
            ]),
        ],
    ),
    dict(
        slug="sustainable-building-in-kenya", img="blog-sustainable-building", cat="Sustainability",
        title="Sustainable Building Techniques for Kenya",
        excerpt="Practical, affordable ways to make a Kenyan building cooler, more efficient and cheaper to run.",
        sections=[
            (None, [
                "Sustainable building is not only about expensive technology. Many of the most effective measures are simple design decisions that also cut running costs for decades.",
            ]),
            ("Design for the climate", [
                ["Orient the building to limit harsh afternoon sun on main rooms",
                 "Use roof overhangs and shading to keep walls cool",
                 "Plan windows for cross-ventilation instead of relying on fans",
                 "Bring in daylight to reduce electricity use"],
            ]),
            ("Insulate the roof", [
                "Roof insulation is one of the best-value upgrades available. It keeps rooms noticeably cooler on sunny days, warmer on cold nights and quieter during heavy rain.",
            ]),
            ("Harvest rainwater", [
                "Gutters feeding storage tanks reduce water bills and give a backup supply during shortages. Plan for this at design stage so downpipes, tank bases and overflow are built in neatly.",
            ]),
            ("Solar and efficient services", [
                "Solar water heating and LED lighting are now standard choices with short payback periods. Wiring a building to be solar-ready makes a future upgrade simple.",
            ]),
            ("Build to last", [
                "The most sustainable building is one that does not need to be repaired or replaced. Good foundations, durable materials and careful workmanship are where sustainability starts.",
            ]),
        ],
    ),
    dict(
        slug="maintaining-your-building", img="blog-maintenance", cat="Maintenance",
        title="How to Maintain Your Building After Construction",
        excerpt="A simple maintenance routine that protects your investment and prevents expensive repairs.",
        sections=[
            (None, [
                "A building that is looked after keeps its value and avoids the big repair bills. A simple routine, done regularly, is all it takes.",
            ]),
            ("Every few months", [
                ["Clear gutters and downpipes, especially before the rains",
                 "Check for leaks under sinks and around toilets",
                 "Look for new cracks, damp patches or peeling paint",
                 "Test outdoor lighting, gate motors and security systems"],
            ]),
            ("Every year", [
                ["Inspect the roof covering, flashings and fixings",
                 "Check waterproofing on flat roofs, balconies and wet areas",
                 "Service water pumps, tanks and solar heaters",
                 "Re-seal joints around windows, showers and kitchen tops"],
            ]),
            ("Every few years", [
                "Repaint exterior walls and steelwork before the finish fails, not after — paint is far cheaper than repairing the surface underneath. Have the electrical installation inspected, especially in older buildings.",
            ]),
            ("Act on small problems early", [
                "A small leak or a hairline crack is cheap to fix today and expensive in a year. If you notice something you are unsure about, <a href=\"contact.html\">ask us to take a look</a>.",
            ]),
        ],
    ),
    dict(
        slug="construction-trends", img="blog-construction-trends", cat="Trends",
        title="5 Key Trends in Modern Construction",
        excerpt="The trends changing how buildings are designed and built — and what they mean for your project.",
        sections=[
            (None, [
                "Construction is changing quickly, in Kenya and around the world. These are the trends we see making the biggest difference to clients.",
            ]),
            ("1. Light-gauge steel", [
                "Steel trusses and framing are replacing timber in many roofs because they are accurate, fast to install and immune to termites.",
            ]),
            ("2. Better planning software", [
                "Scheduling tools such as MS Project let contractors plan every trade, spot clashes before they happen and give clients clear progress reports.",
            ]),
            ("3. Energy-conscious design", [
                "Roof insulation, solar water heating, LED lighting and rainwater harvesting are becoming standard rather than optional extras.",
            ]),
            ("4. Off-site fabrication", [
                "More components — steel doors, gates, trusses, kitchen and wardrobe units — are made in workshops and installed on site, improving quality and reducing time on site.",
            ]),
            ("5. Design-and-build teams", [
                "Clients increasingly prefer one accountable team from design through to handover, rather than coordinating separate designers and trades themselves.",
            ]),
        ],
    ),
    dict(
        slug="technology-in-construction", img="blog-technology", cat="Technology",
        title="The Role of Technology in Construction",
        excerpt="How digital tools — from scheduling to drones — make construction faster, safer and more transparent.",
        sections=[
            (None, [
                "Technology on site is not about gadgets; it is about fewer mistakes, less waste and better communication with clients.",
            ]),
            ("Planning and scheduling", [
                "Digital programmes show every task, its duration and what depends on it. When something slips, the effect on the finish date is visible immediately, so it can be dealt with early.",
            ]),
            ("Design and visualisation", [
                "3D models and renders let clients see a space before it is built, which means decisions are made early and changes on site are rare.",
            ]),
            ("Photos, drones and progress reporting", [
                "Regular photos and aerial views document the work at each stage — useful for quality checks, for clients who cannot visit often, and as a record of what is hidden inside walls and slabs.",
            ]),
            ("Communication", [
                "Simple tools such as WhatsApp updates keep clients informed daily. Technology works best when it makes the project easier to understand, not more complicated.",
            ]),
        ],
    ),
]

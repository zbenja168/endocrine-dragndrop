BRICK = {
    "brick_num": 2,
    "brick_title": "Anatomy of the Endocrine System",
    "games": [
        {
            "slug": "classical_glands",
            "images": {"Parathyroid glands": "pic_img/fig-endo-19-03.jpg", "Adrenal gland": "pic_img/fig-endo-02-14.jpg", "Endocrine pancreas": "pic_img/fig-endo-02-16.jpg"},
            "title": "The Classical Endocrine Glands",
            "subtitle": "Match each gland to its location, its structural organization, and its principal hormones",
            "categories": ["Location", "Structural organization", "Principal hormones"],
            "data": {
                "Pituitary gland": {
                    "Location": "Hypophyseal fossa of the sella turcica at the base of the brain",
                    "Structural organization": "Anterior adenohypophysis and posterior neurohypophysis joined by the infundibulum",
                    "Principal hormones": "GH, TSH, ACTH, prolactin, FSH, LH, ADH, oxytocin"
                },
                "Thyroid gland": {
                    "Location": "Anterior neck, inferior to the larynx and anterior to the upper trachea",
                    "Structural organization": "Right and left lobes joined by a midline isthmus, sometimes a pyramidal lobe",
                    "Principal hormones": "Thyroid hormones and calcitonin"
                },
                "Parathyroid glands": {
                    "Location": "Posterior surface of the thyroid lobes, two superior and two inferior",
                    "Structural organization": "Four tiny glands whose number and position vary considerably",
                    "Principal hormones": "Parathyroid hormone"
                },
                "Adrenal gland": {
                    "Location": "Superomedial to each kidney in perirenal fat within the renal fascia",
                    "Structural organization": "Pyramidal gland with an outer cortex surrounding a central medulla",
                    "Principal hormones": "Mineralocorticoids, glucocorticoids, androgens, epinephrine, norepinephrine"
                },
                "Endocrine pancreas": {
                    "Location": "Posterior abdomen behind the stomach, from the duodenum to the spleen",
                    "Structural organization": "Islets of Langerhans scattered through the head, body, and tail",
                    "Principal hormones": "Insulin, glucagon, somatostatin, pancreatic polypeptide"
                }
            }
        },
        {
            "slug": "pituitary_neighbors",
            "title": "Neighbors of the Pituitary Gland",
            "subtitle": "Match each neighboring structure to its position, what it is, and why it matters clinically",
            "categories": ["Position relative to the pituitary", "What it is", "Clinical significance"],
            "data": {
                "Optic chiasm": {
                    "Position relative to the pituitary": "Immediately superior to the gland",
                    "What it is": "Crossing point of the left and right optic nerves",
                    "Clinical significance": "Gland enlargement compresses it and causes loss of peripheral vision"
                },
                "Cavernous sinus": {
                    "Position relative to the pituitary": "On each side, lateral to the gland",
                    "What it is": "Venous sinus holding the internal carotid artery and several cranial nerves",
                    "Clinical significance": "Tumor extension strikes CN VI first, since it runs free in the sinus"
                },
                "Sphenoid sinus": {
                    "Position relative to the pituitary": "Directly inferior, under the floor of the fossa",
                    "What it is": "Air-filled paranasal sinus communicating with the nasal cavity",
                    "Clinical significance": "Serves as the corridor for transsphenoidal pituitary surgery"
                },
                "Dorsum sellae": {
                    "Position relative to the pituitary": "Behind the gland, forming its posterior limit",
                    "What it is": "Upright bony wall of the sphenoid bone",
                    "Clinical significance": "Bony landmark for reading sellar imaging and planning approach"
                },
                "Infundibulum": {
                    "Position relative to the pituitary": "Above the gland, running up to the hypothalamus",
                    "What it is": "Pituitary stalk carrying portal veins and hypothalamic axons",
                    "Clinical significance": "Anatomic link that lets the CNS control pituitary secretion"
                }
            }
        },
        {
            "slug": "anterior_vs_posterior_pituitary",
            "title": "Anterior versus Posterior Pituitary",
            "subtitle": "Sort each feature under the pituitary lobe it describes",
            "categories": ["Alternative name", "Tissue type", "Link to the hypothalamus", "Hormones released", "Arterial supply", "Vulnerability to ischemia"],
            "data": {
                "Anterior pituitary": {
                    "Alternative name": "Adenohypophysis",
                    "Tissue type": "True glandular tissue that synthesizes its own hormones",
                    "Link to the hypothalamus": "Hypothalamo-hypophyseal portal veins, with no direct neural input",
                    "Hormones released": "GH, TSH, ACTH, prolactin, FSH, and LH",
                    "Arterial supply": "Portal capillaries fed by the superior hypophyseal arteries",
                    "Vulnerability to ischemia": "High; portal perfusion allows necrosis in Sheehan syndrome"
                },
                "Posterior pituitary": {
                    "Alternative name": "Neurohypophysis",
                    "Tissue type": "Nerve fibers from hypothalamic neurons, not a true gland",
                    "Link to the hypothalamus": "Axons descending through the infundibulum from the hypothalamus",
                    "Hormones released": "Antidiuretic hormone and oxytocin",
                    "Arterial supply": "Supplied directly by the inferior hypophyseal arteries",
                    "Vulnerability to ischemia": "Lower, because direct arterial inflow perfuses it"
                }
            }
        },
        {
            "slug": "endocrine_vascular_supply",
            "images": {"Parathyroid glands": "pic_img/fig-endo-19-03.jpg", "Adrenal glands": "pic_img/fig-endo-02-14.jpg"},
            "title": "Blood Supply of the Endocrine Glands",
            "subtitle": "Match each gland to its arterial supply, its venous drainage, and its vascular pearl",
            "categories": ["Arterial supply", "Venous drainage", "Vascular pearl"],
            "data": {
                "Pituitary gland": {
                    "Arterial supply": "Superior and inferior hypophyseal arteries off the internal carotid artery",
                    "Venous drainage": "Into the cavernous sinus and onward to systemic circulation",
                    "Vascular pearl": "The portal system is a communication pathway, not the main arterial supply"
                },
                "Thyroid gland": {
                    "Arterial supply": "Superior thyroid from external carotid, inferior thyroid from thyrocervical trunk",
                    "Venous drainage": "Superior and middle thyroid veins to the internal jugular vein",
                    "Vascular pearl": "An extra thyroid ima artery occasionally supplies the isthmus"
                },
                "Parathyroid glands": {
                    "Arterial supply": "Chiefly branches of the inferior thyroid arteries",
                    "Venous drainage": "Thyroid venous plexus, following the same route as the thyroid",
                    "Vascular pearl": "Shared supply means thyroid surgery can devascularize them"
                },
                "Adrenal glands": {
                    "Arterial supply": "Superior from inferior phrenic, middle from aorta, inferior from renal arteries",
                    "Venous drainage": "One vein per gland: right into the IVC, left into the left renal vein",
                    "Vascular pearl": "Three arterial sources converge on a single draining vein"
                },
                "Pancreas": {
                    "Arterial supply": "Splenic, gastroduodenal, and superior mesenteric artery branches",
                    "Venous drainage": "Splenic and superior mesenteric veins into the portal venous system",
                    "Vascular pearl": "Islets are dispersed, so no single vessel feeds the endocrine portion"
                }
            }
        }
    ]
}

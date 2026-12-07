BRICK = {
    "brick_num": 5,
    "brick_title": "Histology of the Endocrine System",
    "games": [
        {
            "slug": "pituitary_cells",
            "images": {"Acidophils": "pic_img/fig-endo-05-02.jpg", "Basophils": "pic_img/fig-endo-05-02-b.jpg", "Herring bodies": "pic_img/fig-endo-05-04.jpg", "Pituicytes": "pic_img/fig-endo-05-04-b.jpg"},
            "title": "Cells of the Pituitary Gland",
            "subtitle": "Match each pituitary cell or structure to its lobe, its look on H&E, and its job",
            "categories": ["Lobe of the pituitary", "Histologic appearance", "Functional role"],
            "data": {
                "Acidophils": {
                    "Lobe of the pituitary": "Anterior lobe (adenohypophysis)",
                    "Histologic appearance": "Stain with eosin and appear pink",
                    "Functional role": "Produce growth hormone and prolactin"
                },
                "Basophils": {
                    "Lobe of the pituitary": "Anterior lobe (adenohypophysis)",
                    "Histologic appearance": "Stain with hematoxylin and appear bluish-purple",
                    "Functional role": "Produce FSH, LH, ACTH, and TSH (B-FLAT)"
                },
                "Chromophobes": {
                    "Lobe of the pituitary": "Anterior lobe (adenohypophysis)",
                    "Histologic appearance": "Stain poorly with either dye and look pale",
                    "Functional role": "Make no hormone; stem, progenitor, and degranulated cells"
                },
                "Herring bodies": {
                    "Lobe of the pituitary": "Posterior lobe (neurohypophysis)",
                    "Histologic appearance": "Large pink swellings at dilated ends of axons",
                    "Functional role": "Store oxytocin and ADH until they are needed"
                },
                "Pituicytes": {
                    "Lobe of the pituitary": "Posterior lobe (neurohypophysis)",
                    "Histologic appearance": "Supply the nuclei scattered among the axons",
                    "Functional role": "Support the axons and keep them healthy"
                }
            }
        },
        {
            "slug": "thyroid_parathyroid",
            "images": {"Colloid": "pic_img/fig-endo-05-06.jpg", "Follicular epithelial cells": "pic_img/fig-endo-05-06-b.jpg", "Parafollicular (C) cells": "pic_img/fig-endo-05-06-c.jpg", "Oxyphil cells": "pic_img/fig-endo-05-07.jpg", "Chief cells": "pic_img/fig-endo-05-07-b.jpg", "Adipose cells": "pic_img/fig-endo-05-07-c.jpg"},
            "title": "Thyroid and Parathyroid on the Slide",
            "subtitle": "Match each element to its gland, its histologic appearance, and what it does",
            "categories": ["Gland", "Histologic appearance", "Function"],
            "data": {
                "Follicular epithelial cells": {
                    "Gland": "Thyroid",
                    "Histologic appearance": "Simple cuboidal to columnar epithelium lining each follicle",
                    "Function": "Synthesize thyroid hormone and reclaim it from colloid"
                },
                "Colloid": {
                    "Gland": "Thyroid",
                    "Histologic appearance": "Pink gelatinous material filling the center of the follicle",
                    "Function": "Stores thyroid hormone until the body needs it"
                },
                "Parafollicular (C) cells": {
                    "Gland": "Thyroid",
                    "Histologic appearance": "Small scattered cells beside follicles, often hard to identify",
                    "Function": "Secrete calcitonin, which decreases serum calcium"
                },
                "Chief cells": {
                    "Gland": "Parathyroid",
                    "Histologic appearance": "Compact cells with minimal cytoplasm in sheets and vague groups",
                    "Function": "Secrete parathyroid hormone, which raises serum calcium"
                },
                "Oxyphil cells": {
                    "Gland": "Parathyroid",
                    "Histologic appearance": "Large cells with abundant eosinophilic cytoplasm in clusters",
                    "Function": "Degenerated chief cells; some still make low levels of PTH"
                },
                "Adipose cells": {
                    "Gland": "Parathyroid",
                    "Histologic appearance": "Clear fat cells interspersed among the other cell types",
                    "Function": "Stromal filler that secretes no hormone"
                }
            }
        },
        {
            "slug": "adrenal_layers",
            "images": {"Zona glomerulosa": "pic_img/fig-endo-05-11.jpg", "Zona fasciculata": "pic_img/fig-endo-05-11-b.jpg", "Zona reticularis": "pic_img/fig-endo-05-11-c.jpg", "Adrenal medulla": "pic_img/fig-endo-05-12.jpg"},
            "title": "Layers of the Adrenal Gland (GFR)",
            "subtitle": "Sort each feature under the adrenal layer it belongs to",
            "categories": ["Position in the gland", "Cell arrangement", "Hormones secreted", "What those hormones regulate"],
            "data": {
                "Zona glomerulosa": {
                    "Position in the gland": "Outermost cortical layer and the thinnest of the three",
                    "Cell arrangement": "Small cells packed into little spherical groups (glomus, ball of thread)",
                    "Hormones secreted": "Mineralocorticoids such as aldosterone",
                    "What those hormones regulate": "Blood pressure and the sodium and potassium levels"
                },
                "Zona fasciculata": {
                    "Position in the gland": "Middle cortical layer and the thickest of the three",
                    "Cell arrangement": "Large lipid-filled cells with clear cytoplasm strung into long cords",
                    "Hormones secreted": "Glucocorticoids such as cortisol",
                    "What those hormones regulate": "Blood pressure, metabolism, and immune function during stress"
                },
                "Zona reticularis": {
                    "Position in the gland": "Innermost layer of the cortex",
                    "Cell arrangement": "Compact cells in a meandering, net-like irregular pattern",
                    "Hormones secreted": "Sex steroids such as DHEA",
                    "What those hormones regulate": "Development and function of the reproductive system"
                },
                "Adrenal medulla": {
                    "Position in the gland": "Core of the gland, deep to the entire cortex",
                    "Cell arrangement": "Clusters of chromaffin cells lacking axons and dendrites",
                    "Hormones secreted": "Epinephrine and norepinephrine",
                    "What those hormones regulate": "Fight-or-flight surge in heart rate, BP, and blood sugar"
                }
            }
        },
        {
            "slug": "hormone_source_match",
            "title": "Trace the Hormone Back to Its Slide",
            "subtitle": "Match each hormone to the cell that makes it, the gland it comes from, and how that tissue looks",
            "categories": ["Cell of origin", "Gland or region", "Appearance of that tissue"],
            "data": {
                "Growth hormone": {
                    "Cell of origin": "Acidophils",
                    "Gland or region": "Anterior pituitary",
                    "Appearance of that tissue": "Pink eosin-stained glandular cells arranged in clusters"
                },
                "Oxytocin and ADH": {
                    "Cell of origin": "Secretory neurons of the hypothalamus",
                    "Gland or region": "Posterior pituitary",
                    "Appearance of that tissue": "Long thin string-like axons studded with pink Herring bodies"
                },
                "Calcitonin": {
                    "Cell of origin": "Parafollicular (C) cells",
                    "Gland or region": "Thyroid gland",
                    "Appearance of that tissue": "Small cells tucked alongside colloid-filled follicles"
                },
                "Parathyroid hormone": {
                    "Cell of origin": "Chief cells",
                    "Gland or region": "Parathyroid glands",
                    "Appearance of that tissue": "Sheets of compact cells with scant cytoplasm plus some fat"
                },
                "Insulin": {
                    "Cell of origin": "Beta cells",
                    "Gland or region": "Islets of Langerhans of the pancreas",
                    "Appearance of that tissue": "Rounded cell clusters ringed by exocrine serous acini"
                },
                "Epinephrine": {
                    "Cell of origin": "Chromaffin cells",
                    "Gland or region": "Adrenal medulla",
                    "Appearance of that tissue": "Clumps of modified sympathetic neurons without processes"
                }
            }
        }
    ]
}

BRICK = {
    "brick_num": 11,
    "brick_title": "Hypothyroidism: Primary and Central Patterns, Hashimoto Thyroiditis, and Myxedema Coma",
    "games": [
        {
            "slug": "primary_vs_central",
            "title": "Primary vs Central vs Subclinical Hypothyroidism",
            "subtitle": "Sort each laboratory and management feature under the hypothyroid pattern it defines",
            "categories": ["Thyroid-stimulating hormone level", "Free thyroxine level", "Level of dysfunction", "Representative cause", "Signal that guides levothyroxine therapy"],
            "data": {
                "Primary hypothyroidism": {
                    "Thyroid-stimulating hormone level": "Elevated, the pituitary responding appropriately to hormone deficiency",
                    "Free thyroxine level": "Low, because the failing gland cannot make enough hormone",
                    "Level of dysfunction": "The thyroid gland itself",
                    "Representative cause": "Hashimoto thyroiditis, thyroidectomy, or radioactive iodine treatment",
                    "Signal that guides levothyroxine therapy": "Thyroid-stimulating hormone usually guides replacement"
                },
                "Central hypothyroidism": {
                    "Thyroid-stimulating hormone level": "Low or inappropriately normal despite a low free thyroxine",
                    "Free thyroxine level": "Low, because the gland is never adequately stimulated",
                    "Level of dysfunction": "The hypothalamus or pituitary",
                    "Representative cause": "Pituitary mass or other hypothalamic-pituitary disease",
                    "Signal that guides levothyroxine therapy": "Free thyroxine and clinical status, since TSH is unreliable"
                },
                "Subclinical primary hypothyroidism": {
                    "Thyroid-stimulating hormone level": "Elevated, the earliest signal of thyroid underfunction",
                    "Free thyroxine level": "Still within the reference range",
                    "Level of dysfunction": "The thyroid gland, but only mildly underperforming",
                    "Representative cause": "Early thyroid underfunction before free thyroxine falls",
                    "Signal that guides levothyroxine therapy": "Thyroid-stimulating hormone, the one abnormal value being followed"
                }
            }
        },
        {
            "slug": "myxedema_vs_edema",
            "title": "Myxedema, Pitting Edema, and Pretibial Myxedema",
            "subtitle": "Place each feature under the type of tissue swelling it describes",
            "categories": ["What accumulates in the tissue", "Behavior under pressure", "Underlying disease state", "Typical distribution", "Other findings it explains"],
            "data": {
                "Hypothyroid myxedema": {
                    "What accumulates in the tissue": "Hydrophilic glycosaminoglycans, including hyaluronic acid-rich mucopolysaccharides",
                    "Behavior under pressure": "Thickened, doughy, and often nonpitting",
                    "Underlying disease state": "Severe or longstanding hypothyroidism",
                    "Typical distribution": "Periorbital puffiness, coarse facies, macroglossia, thick skin, swollen hands and feet",
                    "Other findings it explains": "Carpal tunnel syndrome from swelling around the median nerve, and hoarseness"
                },
                "Ordinary pitting edema": {
                    "What accumulates in the tissue": "Excess free fluid within the interstitial space",
                    "Behavior under pressure": "Displaced by pressure, leaving a pit behind",
                    "Underlying disease state": "Salt-and-water overload rather than thyroid disease",
                    "Typical distribution": "Dependent areas where displaceable fluid collects",
                    "Other findings it explains": "Nothing thyroid-specific; it reflects fluid balance alone"
                },
                "Pretibial myxedema": {
                    "What accumulates in the tissue": "Glycosaminoglycan-rich dermal swelling localized to the shins",
                    "Behavior under pressure": "Firm nonpitting plaques that do not indent",
                    "Underlying disease state": "Graves disease with thyroid-stimulating hormone receptor antibody activity",
                    "Typical distribution": "Classically the shins, also called thyroid dermopathy",
                    "Other findings it explains": "Belongs with the hyperthyroidism and Graves disease material"
                }
            }
        },
        {
            "slug": "chronic_coma_congenital",
            "images": {"Myxedema coma": "pic_img/fig-endo-11-05.jpg"},
            "title": "Chronic Hypothyroidism, Myxedema Coma, and Congenital Hypothyroidism",
            "subtitle": "Sort each clinical descriptor under the form of hypothyroidism it fits",
            "categories": ["Who presents this way", "Hallmark findings", "Laboratory clue", "Typical trigger or timing", "Management priority"],
            "data": {
                "Chronic hypothyroidism": {
                    "Who presents this way": "Adult with gradual, nonspecific symptoms building over months",
                    "Hallmark findings": "Fatigue, cold intolerance, constipation, dry coarse skin, bradycardia",
                    "Laboratory clue": "High TSH with low free thyroxine, often with positive anti-TPO antibodies",
                    "Typical trigger or timing": "Slow autoimmune or postablative loss of gland function",
                    "Management priority": "Oral levothyroxine titrated against the right monitoring signal"
                },
                "Myxedema coma": {
                    "Who presents this way": "Patient with untreated hypothyroidism overwhelmed by an acute stressor",
                    "Hallmark findings": "Hypothermia, hypotension, hypoventilation, confusion or stupor",
                    "Laboratory clue": "Hyponatremia, hypoglycemia, and hypercapnia on top of the hypothyroid pattern",
                    "Typical trigger or timing": "Infection, cold exposure, surgery, trauma, sedatives, opioids, or missed doses",
                    "Management priority": "ICU supportive care, IV thyroid hormone, empiric stress-dose glucocorticoids, treat the trigger"
                },
                "Congenital hypothyroidism": {
                    "Who presents this way": "Newborn identified on the state newborn screening panel",
                    "Hallmark findings": "Prolonged jaundice, poor feeding, hypotonia, macroglossia, umbilical hernia",
                    "Laboratory clue": "Elevated TSH with low thyroxine on the newborn screen",
                    "Typical trigger or timing": "Thyroid malformation or ectopic gland present from birth",
                    "Management priority": "Start replacement early, since IQ loss begins by day 16 of life"
                }
            }
        },
        {
            "slug": "thyroid_lookalikes",
            "images": {"Hashimoto thyroiditis": "pic_img/fig-endo-11-03.jpg", "Papillary thyroid carcinoma": "pic_img/fig-endo-13-03.jpg", "Medullary thyroid carcinoma": "pic_img/fig-endo-15-07.jpg"},
            "title": "Thyroid Disorders That Mimic Hashimoto Thyroiditis",
            "subtitle": "Match each thyroid disorder to its underlying process, biopsy finding, and bedside clue",
            "categories": ["Underlying process", "Biopsy or histologic finding", "Bedside clue"],
            "data": {
                "Hashimoto thyroiditis": {
                    "Underlying process": "Autoimmune lymphocytic destruction of thyroid follicles",
                    "Biopsy or histologic finding": "Lymphocytic infiltrate with germinal centers and Hürthle cell change",
                    "Bedside clue": "Painless enlarged gland, gradual hypothyroid symptoms, positive anti-TPO antibodies"
                },
                "Graves disease": {
                    "Underlying process": "Activating thyroid-stimulating hormone receptor antibodies driving the gland",
                    "Biopsy or histologic finding": "Diffuse follicular hyperplasia with scalloped colloid",
                    "Bedside clue": "Hyperthyroid symptoms, sometimes with pretibial myxedema over the shins"
                },
                "Acute suppurative thyroiditis": {
                    "Underlying process": "Acute bacterial infection of the thyroid gland",
                    "Biopsy or histologic finding": "Suppurative neutrophilic inflammation with abscess formation",
                    "Bedside clue": "Painful, tender thyroid accompanied by infectious symptoms"
                },
                "Papillary thyroid carcinoma": {
                    "Underlying process": "Malignant neoplasm arising from thyroid follicular epithelium",
                    "Biopsy or histologic finding": "Papillary nuclear grooves and psammoma bodies",
                    "Bedside clue": "Discrete thyroid nodule rather than a diffuse autoimmune process"
                },
                "Medullary thyroid carcinoma": {
                    "Underlying process": "Neoplastic proliferation of parafollicular C cells",
                    "Biopsy or histologic finding": "Medullary nests of C cells producing calcitonin",
                    "Bedside clue": "Thyroid mass whose tumor marker is calcitonin"
                }
            }
        }
    ]
}

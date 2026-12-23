#!/usr/bin/env python3
"""Marge par vente en dropshipping. Montants en euros."""
import argparse


def calculer(prix, produit, livraison, douane=0.0, pub=0.0, tva=20.0,
             frais_pct=2.9, frais_fixe=0.30, remboursement=5.0):
    ca_ht = prix / (1 + tva / 100)
    ca_net = ca_ht * (1 - remboursement / 100)
    frais = prix * frais_pct / 100 + frais_fixe
    cpa_max = ca_net - produit - livraison - douane - frais
    benefice = cpa_max - pub
    return {
        "ca_ht": ca_ht,
        "pertes_remboursement": ca_ht - ca_net,
        "frais_paiement": frais,
        "cpa_max": cpa_max,
        "benefice": benefice,
        "benefice_pct": benefice / prix * 100,
        "roas_min": prix / cpa_max if cpa_max > 0 else None,
    }


def verdict(r):
    if r["benefice"] <= 0:
        return "À PERTE"
    return "FRAGILE" if r["benefice_pct"] < 10 else "RENTABLE"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--prix", type=float, required=True, help="prix de vente TTC")
    p.add_argument("--produit", type=float, required=True)
    p.add_argument("--livraison", type=float, required=True)
    p.add_argument("--douane", type=float, default=0.0)
    p.add_argument("--pub", type=float, default=0.0, help="publicité par vente")
    p.add_argument("--tva", type=float, default=20.0)
    p.add_argument("--frais-pct", type=float, default=2.9)
    p.add_argument("--frais-fixe", type=float, default=0.30)
    p.add_argument("--remboursement", type=float, default=5.0)
    a = vars(p.parse_args())
    if a["prix"] <= 0:
        p.error("le prix doit être supérieur à 0")
    if any(v < 0 for v in a.values()):
        p.error("les valeurs ne peuvent pas être négatives")
    if a["remboursement"] > 100:
        p.error("le taux de remboursement ne peut pas dépasser 100")

    r = calculer(**a)
    print(f"Prix de vente TTC        {a['prix']:8.2f} €")
    print(f"Chiffre d'affaires HT    {r['ca_ht']:8.2f} €")
    print(f"Pertes remboursements    {-r['pertes_remboursement']:8.2f} €")
    print(f"Produit                  {-a['produit']:8.2f} €")
    print(f"Livraison                {-a['livraison']:8.2f} €")
    print(f"Douane                   {-a['douane']:8.2f} €")
    print(f"Frais de paiement        {-r['frais_paiement']:8.2f} €")
    print(f"CPA maximum              {r['cpa_max']:8.2f} €")
    print(f"Publicité par vente      {-a['pub']:8.2f} €")
    print(f"BÉNÉFICE PAR VENTE       {r['benefice']:8.2f} € ({r['benefice_pct']:.1f} % du prix)")
    roas = f"{r['roas_min']:.2f}" if r["roas_min"] else "impossible, perte avant publicité"
    print(f"ROAS minimum             {roas}")
    print(f"Verdict : {verdict(r)}")

    print("\nScénarios (bénéfice par vente)")
    for nom, chg in (("Prix actuel", {}), ("Prix + 10 %", {"prix": a["prix"] * 1.1}),
                     ("Publicité + 30 %", {"pub": a["pub"] * 1.3})):
        s = calculer(**{**a, **chg})
        print(f"  {nom:<18} {s['benefice']:8.2f} €  {verdict(s)}")


if __name__ == "__main__":
    main()

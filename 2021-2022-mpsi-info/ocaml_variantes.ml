(* Consigne : représenter un disque ou un rectangle avec un type variante.
   Exemple : ./exercise rectangle 3 4 affiche
   "aire=12.000000 perimetre=14.000000".
   Les dimensions doivent être finies et strictement positives. *)

type forme = Disque of float | Rectangle of float * float

let verifier_dimension x =
  match classify_float x with
  | FP_nan | FP_infinite -> invalid_arg "dimensions finies requises"
  | _ -> if x <= 0. then invalid_arg "dimensions strictement positives requises"

let mesures = function
  | Disque rayon ->
      verifier_dimension rayon;
      let pi = 4. *. atan 1. in
      (pi *. rayon *. rayon, 2. *. pi *. rayon)
  | Rectangle (largeur, hauteur) ->
      verifier_dimension largeur;
      verifier_dimension hauteur;
      (largeur *. hauteur, 2. *. (largeur +. hauteur))

let lire_forme = function
  | ["disque"; rayon] -> Disque (float_of_string rayon)
  | ["rectangle"; largeur; hauteur] -> Rectangle (float_of_string largeur, float_of_string hauteur)
  | _ -> invalid_arg "usage : disque R ou rectangle L H"

let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    let aire, perimetre = mesures (lire_forme arguments) in
    Printf.printf "aire=%.6f perimetre=%.6f\n" aire perimetre
  with
  | Failure _ -> prerr_endline "Erreur : dimensions numériques requises."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2

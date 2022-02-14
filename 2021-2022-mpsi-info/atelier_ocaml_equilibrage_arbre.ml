(* Mesurer la hauteur d’un arbre de recherche construit par insertions.
   Exemple CLI : extension 1 2 3 4 5
   Version base puis extension ; bibliothèque standard uniquement. *)
type arbre = Vide | Noeud of int*arbre*arbre
let rec inserer x = function Vide -> Noeud(x,Vide,Vide) | Noeud(v,g,d) as a -> if x=v then a else if x<v then Noeud(v,inserer x g,d) else Noeud(v,g,inserer x d)
let creer xs=List.fold_left (fun a x->inserer x a) Vide xs
let rec hauteur = function Vide -> 0 | Noeud(_,g,d) -> 1+max (hauteur g) (hauteur d)
let equilibrer arbre =
 let rec infixe a suite=match a with Vide -> suite | Noeud(x,g,d) -> infixe g (x::infixe d suite) in
 let donnees=Array.of_list (infixe arbre []) in
 let rec construire a b=if a>=b then Vide else let m=(a+b)/2 in Noeud(donnees.(m),construire a m,construire (m+1) b) in
 construire 0 (Array.length donnees)
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (Printf.printf "%d\n" (hauteur (creer (entiers args))))
  | "extension" :: args -> (let a=creer (entiers args) in Printf.printf "avant=%d apres=%d\n" (hauteur a) (hauteur (equilibrer a)))

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2

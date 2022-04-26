(* Construire un graphe d’arêtes puis parcourir une composante.
   Exemple CLI : extension 1 4 1:2 1:3 2:4
   Version base puis extension ; bibliothèque standard uniquement. *)
let voisins graphe v=try List.assoc v graphe with Not_found -> []
let ajouter graphe a b = let precedents=voisins graphe a in (a,precedents@[b])::List.remove_assoc a graphe
let lire_aretes args = List.fold_left (fun g texte->match String.split_on_char ':' texte with [a;b] -> ajouter g (int_of_string a) (int_of_string b) | _ -> invalid_arg "arête au format a:b") [] args
let profondeur graphe debut = let rec lire pile vus ordre=match pile with [] -> List.rev ordre | x::xs -> if List.mem x vus then lire xs vus ordre else lire (voisins graphe x@xs) (x::vus) (x::ordre) in lire [debut] [] []
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (match args with s::aretes -> print_endline (texte (profondeur (lire_aretes aretes) (int_of_string s))) | _ -> invalid_arg "départ requis")

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2

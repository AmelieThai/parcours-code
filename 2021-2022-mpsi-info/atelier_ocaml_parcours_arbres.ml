(* Construire un arbre équilibré puis lire son parcours infixe.
   Exemple CLI : extension 1 2 3 4 5 6 7
   Version base puis extension ; bibliothèque standard uniquement. *)
type arbre = Vide | Noeud of int*arbre*arbre
let rec couper n xs = if n=0 then ([],xs) else match xs with [] -> ([],[]) | x::suite -> let a,b=couper (n-1) suite in (x::a,b)
let rec construire xs = match xs with [] -> Vide | _ -> let a,b=couper (List.length xs/2) xs in match b with [] -> Vide | x::suite -> Noeud(x,construire a,construire suite)
let infixe arbre = let rec lire a suite=match a with Vide -> suite | Noeud(x,g,d) -> lire g (x::lire d suite) in lire arbre []
let largeur arbre = let rec lire file acc=match file with [] -> List.rev acc | Vide::suite -> lire suite acc | Noeud(x,g,d)::suite -> lire (suite@[g;d]) (x::acc) in lire [arbre] []
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (print_endline (texte (infixe (construire (entiers args)))))
  | "extension" :: args -> (print_endline (texte (largeur (construire (entiers args)))))

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2

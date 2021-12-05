(* Empiler une liste puis retirer son sommet.
   Exemple CLI : extension a(())b
   Version base puis extension ; bibliothèque standard uniquement. *)
let empiler x pile = x::pile
let depiler = function [] -> None | x::xs -> Some(x,xs)
let construire xs = List.fold_left (fun p x -> empiler x p) [] xs
let equilibre texte =
 let pile=ref [] and valide=ref true in
 String.iter (fun c -> if c='(' then pile:=c::!pile else if c=')' then match !pile with [] -> valide:=false | _::suite -> pile:=suite) texte;
 !valide && !pile=[]
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (match depiler (construire (entiers args)) with None -> print_endline "vide" | Some(x,xs) -> Printf.printf "sommet=%d reste=%s\n" x (texte xs))
  | "extension" :: args -> (match args with [s] -> Printf.printf "%b\n" (equilibre s) | _ -> invalid_arg "une chaîne requise")

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2

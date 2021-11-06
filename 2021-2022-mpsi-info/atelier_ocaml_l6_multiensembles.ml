(* Représenter les multiplicités d’une liste triée.
   Exemple CLI : extension 1,2,2 2,3
   Version base puis extension ; bibliothèque standard uniquement. *)
let frequences xs =
 let rec compter acc = function [] -> List.rev acc | x::xs -> (match acc with (v,n)::suite when v=x -> compter ((v,n+1)::suite) xs | _ -> compter ((x,1)::acc) xs) in
 compter [] (List.sort compare xs)
let montrer xs = String.concat " " (List.map (fun(v,n)->Printf.sprintf "%d:%d" v n) xs)
let addition a b = frequences (a@b)
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (print_endline (montrer (frequences (entiers args))))
  | "extension" :: args -> (match args with [a;b] -> print_endline (montrer (addition (csv a) (csv b))) | _ -> invalid_arg "deux listes CSV requises")

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2

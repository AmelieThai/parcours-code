(* Séparer une liste en conservant l’ordre dans chaque groupe.
   Exemple CLI : extension 3 4 1 3 2
   Version base puis extension ; bibliothèque standard uniquement. *)
let rec partition pred = function [] -> ([],[]) | x::xs -> let a,b=partition pred xs in if pred x then (x::a,b) else (a,x::b)
let parite xs = partition (fun x -> x mod 2=0) xs
let autour pivot xs = partition (fun x -> x<pivot) xs
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (let a,b=parite (entiers args) in Printf.printf "pairs=%s;impairs=%s\n" (texte a) (texte b))
  | "extension" :: args -> (match args with p::xs -> let a,b=autour (int_of_string p) (entiers xs) in Printf.printf "inferieurs=%s;autres=%s\n" (texte a) (texte b) | _ -> invalid_arg "pivot requis")

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2

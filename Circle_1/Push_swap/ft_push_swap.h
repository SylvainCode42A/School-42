/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_push_swap.h                                     :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2026/02/13 12:53:16 by slidriss          #+#    #+#             */
/*   Updated: 2026/02/24 23:28:27 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#ifndef FT_PUSH_SWAP_H
# define FT_PUSH_SWAP_H

# include "ft_printf/ft_printf.h"
# include <limits.h>
# include <stddef.h>
# include <stdlib.h>
# include <string.h>
# include <unistd.h>

typedef struct s_list
{
	int				data;
	struct s_list	*next;
}					t_list;

typedef struct s_ctrl
{
	char			*strat;
	int				bench;
	size_t			count_ra;
	size_t			count_rb;
	size_t			count_rr;
	size_t			count_pb;
	size_t			count_pa;
	size_t			count_sa;
	size_t			count_sb;
	size_t			count_ss;
	size_t			count_rra;
	size_t			count_rrb;
	size_t			count_rrr;
	float			count_disorder;
	size_t			len_list;
	t_list			*first;
	t_list			*last;
}					t_ctrl;

/*-----------ALGOS-----------*/
void				push_a_to_b(t_list **b, t_ctrl *ctrl);
void				push_b_to_a(t_list **b, t_ctrl *ctrl);
void				reverse_rotate_a(t_ctrl *ctrl);
void				reverse_rotate_b(t_list **b, t_ctrl *ctrl);
int					reverse_rotate_a_silent(t_ctrl *ctrl);
int					reverse_rotate_b_silent(t_list **b);
void				reverse_rotate_a_b(t_list **b, t_ctrl *ctrl);
void				rotate_a(t_ctrl *ctrl);
void				rotate_b(t_list **b, t_ctrl *ctrl);
int					rotate_a_silent(t_ctrl *ctrl);
int					rotate_b_silent(t_list **b);
void				rotate_a_b(t_list **b, t_ctrl *ctrl);
void				swap_a(t_ctrl *ctrl);
int					swap_a_silent(t_ctrl *ctrl);
void				swap_b(t_list **b, t_ctrl *ctrl);
int					swap_b_silent(t_list **b);
void				swap_a_b(t_list **b, t_ctrl *ctrl);

/*-----------UTILS_MODES-----------*/
int					search_min(t_ctrl *ctrl);
int					is_sorted(t_ctrl *ctrl);
int					size_list_a(t_ctrl *ctrl);
int					size_list_b(t_list *b);
int					size_max_bit(int max);
int					search_max(t_ctrl *ctrl);

/*-----------UTILS_LIST-----------*/
void				free_list(t_list **a, t_list **b);
void				print_list(t_list *a);
t_list				*ft_create_elem(int data);
void				ft_lstback(int data, t_ctrl *ctrl);

/*-----------UTILS_LIST2-----------*/
int                 ft_strlen(char const *s);
int	                count_words(char const *s, char c);
char	            **ft_split(char const *s, char c);
char	            *ft_substr(char const *s, unsigned int start, size_t len);

/*-----------UTILS_FCTS-----------*/
void				ft_putfloat(float nb);
int					ft_strcmp(const char *s1, const char *s2);
int					parse_int_strict(char *s, int *out);
long				ft_atol(const char *str);
void				ft_putstr_fd2(const char *s);
void				ft_putnbr_fd2(size_t n);

/*-----------MODES-----------*/

int					get_pos_min(t_ctrl *ctrl);
void				simple_mode_large(t_ctrl *ctrl, t_list **b);
void				move_min_to_top(t_ctrl *ctrl, int pos);
void				simple_mode_for_4(t_list **b, t_ctrl *ctrl);
void				simple_mode_for_3(t_ctrl *ctrl);
void				simple_mode_for_2(t_ctrl *ctrl);
void				simple_mode(t_ctrl *ctrl, t_list **b);

int					ft_sqrt(int size);
int					find_pos_in_chunk(t_list *lst, int chunk_id,
						int chunk_size);
void				smart_rotate(t_ctrl *ctrl, int pos);
void				insertion_sort(int *arr, int size);
void				map_values_to_ranks(t_list *lst, int *arr, int size);
void				normalize_list(t_ctrl *ctrl);
int					find_max_pos(t_list *b);
void				smart_rotate_b(t_ctrl *ctrl, t_list **b, int pos);
void				push_chunks_to_b(t_ctrl *ctrl, t_list **b);
void				retrieve_b_to_a(t_ctrl *ctrl, t_list **b);
void				medium_mode(t_ctrl *ctrl, t_list **b);

void				complex_mode(t_ctrl *ctrl, t_list **b);
void				radix_sort(t_ctrl *ctrl, t_list **b, int i, int val_min);

/*-----------PUSH_SWAP-----------*/
void				init_ctrl(t_ctrl **ctrl);
void				take_strat(int argc, char **argv, t_ctrl *ctrl);
int                 if_strat(t_ctrl *ctrl, char **argv, int i);
void                free_all(t_ctrl *ctrl);
void				ok_for_list(char *arg, t_ctrl *ctrl);
int					verify_sign(const char *s);
int					verify_double(t_ctrl *ctrl);
size_t				total_for_bench(t_ctrl *ctrl);
void				print_op(t_ctrl *ctrl);
void				print_bench(t_ctrl *ctrl);
void				count_disorder_list(t_ctrl *ctrl);
void				adaptive_mode(t_ctrl *ctrl, t_list **b);
void				get_strategie(t_ctrl *ctrl, t_list **b);
int					free_if_disorder_null(t_ctrl *ctrl);
t_list				*ft_push_swap(int argc, char **argv, t_ctrl *ctrl);

#endif
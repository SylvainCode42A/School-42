/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_create_elem.c                                   :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/13 13:10:14 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/13 18:06:02 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_list.h"

void ft_putnbr(int n)
{
    char c;
    
    if (n >= 10)
        ft_putnbr(n / 10);
    c = (n % 10) + '0';
    write(1, &c, 1);
}

t_list *ft_create_elem(void *data)
{
    t_list *node = malloc(sizeof(t_list));
    if (!node)
        return NULL;
    node->data = data;
    node->next = NULL;
    return node;
}

int main(void)
{
    int valeur;
    int tab[3] = {3, 7, 9};

    t_list *node1 = ft_create_elem(&tab[0]);
    t_list *node2 = ft_create_elem(&tab[1]);
    t_list *node3 = ft_create_elem(&tab[2]);

    node1->next = node2;
    node2->next = node3;
    node3->next = NULL;

    t_list *current = node1; 
    while (current != NULL)
    {
        valeur = *(int *)current->data;
        ft_putnbr(valeur);
        write (1, "\n", 1);
        current = current->next;
    }
    return 0;
}

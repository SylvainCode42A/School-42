/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_list_sort.c                                     :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/15 12:39:17 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/15 15:05:22 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_list.h"

int	ft_strcmp(void *s1, void *s2)
{
	int	i;
    char *str1 = (char *)s1;
    char *str2 = (char *)s2;
	i = 0;
	while (str1[i] != '\0' && str2[i] != '\0')
	{
		if (!(str1[i] == str2[i]))
		{
			return (str1[i] - str2[i]);
		}
		i++;
	}
	return (str1[i] - str2[i]);
}

void ft_list_sort(t_list **begin_list, int (*cmp)(void *, void *))
{
    if (!*begin_list || !begin_list)
        return ;
    t_list *i = *begin_list;
    t_list *j;
    void *temp;
    while (i != NULL && i->next != NULL)
    {
        j = i->next;
        while (j != NULL)
        {
            if (cmp(i->data, j->data) > 0)
            {
                temp = i->data;
                i->data = j->data;
                j->data = temp;
            }
            j = j->next;
        }
        i = i->next;
    }
}

int main (void)
{
    ft_list_sort(&node, ft_strcmp);
    return 0;
}
